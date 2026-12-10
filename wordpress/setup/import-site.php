<?php
/**
 * Happy Shot — content importer (WordPress + Polylang + Elementor Free).
 *
 * Creates both language versions of every page, imports the Elementor JSON
 * templates into them, links the translations, builds the per-language menus,
 * the footer widgets and the brand settings.
 *
 * Run with WP-CLI from the WordPress root:
 *
 *     wp eval-file wordpress/setup/import-site.php
 *
 * It is idempotent: pages are matched by their `_hs_key` meta + language, so
 * re-running updates the existing pages instead of duplicating them.
 *
 * Environment:
 *   HS_CONTENT_DIR     folder holding pages.json        (default /hs/content)
 *   HS_TEMPLATE_DIR    folder holding page-*.json       (default <content>/../elementor-templates)
 *   HS_ASSETS_DIR      folder holding the images        (default /hs/assets/images)
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit( 1 );
}

$hs_content_dir = rtrim( getenv( 'HS_CONTENT_DIR' ) ?: '/hs/content', '/' );
$hs_tpl_dir     = rtrim( getenv( 'HS_TEMPLATE_DIR' ) ?: dirname( $hs_content_dir ) . '/elementor-templates', '/' );
$hs_assets_dir  = rtrim( getenv( 'HS_ASSETS_DIR' ) ?: '/hs/assets/images', '/' );

$manifest_file = $hs_content_dir . '/pages.json';
if ( ! file_exists( $manifest_file ) ) {
	echo "[import] pages.json not found at {$manifest_file}\n";
	exit( 1 );
}

$manifest = json_decode( file_get_contents( $manifest_file ), true );
if ( ! is_array( $manifest ) ) {
	echo "[import] pages.json is not valid JSON\n";
	exit( 1 );
}

$LANGS = array_column( $manifest['languages'], 'slug' );
$DEFAULT_LANG = 'fa';
foreach ( $manifest['languages'] as $language ) {
	if ( ! empty( $language['default'] ) ) {
		$DEFAULT_LANG = $language['slug'];
	}
}

/* ------------------------------------------------------------------ utils */

function hs_log( $message ) {
	if ( class_exists( 'WP_CLI' ) ) {
		WP_CLI::log( $message );
	} else {
		echo $message . "\n";
	}
}

/**
 * Find a page by importer key + language.
 */
function hs_find_page( $key, $lang ) {
	$query = new WP_Query(
		array(
			'post_type'      => 'page',
			'post_status'    => array( 'publish', 'draft' ),
			'meta_key'       => '_hs_key',
			'meta_value'     => $key,
			'posts_per_page' => 1,
			'fields'         => 'ids',
			'lang'           => $lang,
			'no_found_rows'  => true,
		)
	);
	if ( empty( $query->posts ) ) {
		return 0;
	}
	return (int) $query->posts[0];
}

/**
 * Write one Polylang option through the plugin's own (validating) options API.
 *
 * @param string $key   Option key.
 * @param mixed  $value Option value.
 */
function hs_set_pll_option( $key, $value ) {
	if ( function_exists( 'PLL' ) && isset( PLL()->options ) && method_exists( PLL()->options, 'set' ) ) {
		$result = PLL()->options->set( $key, $value );
		// Polylang reports "no change needed" as an error with an empty message.
		if ( is_wp_error( $result ) && $result->get_error_message() ) {
			hs_log( '[import] Polylang rejected ' . $key . ': ' . $result->get_error_message() );
		}
		return;
	}

	$pll         = get_option( 'polylang' );
	$pll[ $key ] = $value;
	update_option( 'polylang', $pll );
}

/**
 * Persist every Polylang option set through hs_set_pll_option().
 */
function hs_save_pll_options() {
	if ( function_exists( 'PLL' ) && isset( PLL()->options ) && method_exists( PLL()->options, 'save_all' ) ) {
		PLL()->options->save_all();
	}
}

/**
 * Swap the portable [hs_form type="…"] placeholders for the real Fluent Forms
 * shortcodes, so the imported page contains a shortcode the owner recognises.
 *
 * @param mixed $node Elementor data node.
 * @return mixed
 */
function hs_resolve_form_shortcodes( $node ) {
	static $forms = null;

	if ( null === $forms ) {
		$forms = get_option( 'hs_forms', array() );
	}

	if ( is_string( $node ) ) {
		return preg_replace_callback(
			'/\[hs_form\s+type=["\']([a-z_]+)["\']\]/',
			function ( $matches ) use ( $forms ) {
				$type = $matches[1];
				return ! empty( $forms[ $type ] ) ? '[fluentform id="' . (int) $forms[ $type ] . '"]' : '';
			},
			$node
		);
	}

	if ( is_array( $node ) ) {
		foreach ( $node as $key => $value ) {
			$node[ $key ] = hs_resolve_form_shortcodes( $value );
		}
	}

	return $node;
}

/**
 * Replace the template's asset URLs with the imported attachment URLs/IDs so
 * Elementor renders real responsive images.
 */
function hs_substitute_images( $node, $map ) {
	if ( ! is_array( $node ) ) {
		return $node;
	}
	if ( isset( $node['url'] ) && is_string( $node['url'] ) ) {
		$base = basename( $node['url'] );
		if ( isset( $map[ $base ] ) ) {
			$node['url'] = $map[ $base ]['url'];
			$node['id']  = $map[ $base ]['id'];
		}
	}
	foreach ( $node as $key => $value ) {
		$node[ $key ] = hs_substitute_images( $value, $map );
	}
	return $node;
}

/* -------------------------------------------------------------- languages */

if ( function_exists( 'PLL' ) && PLL()->model ) {
	foreach ( $manifest['languages'] as $language ) {
		if ( ! PLL()->model->get_language( $language['slug'] ) ) {
			PLL()->model->add_language(
				array(
					'name'       => $language['name'],
					'slug'       => $language['slug'],
					'locale'     => $language['locale'],
					'rtl'        => ! empty( $language['rtl'] ) ? 1 : 0,
					'term_group' => 0,
					'flag'       => 'fa' === $language['slug'] ? 'ir' : 'us',
				)
			);
			hs_log( '[import] added language ' . $language['slug'] );
		}
	}
	PLL()->model->clean_languages_cache();

	/* Polylang 3.7+ validates its options through a typed options API: writing the
	   raw option is silently reverted, so go through set(). Order matters —
	   force_lang must be set before hide_default. */
	hs_set_pll_option( 'default_lang', $DEFAULT_LANG );
	hs_set_pll_option( 'force_lang', 1 );      // language in the directory: /fa/ … /en/
	hs_set_pll_option( 'hide_default', false ); // keep the default language in the URL
	hs_set_pll_option( 'redirect_lang', true ); // serve the static front page at /fa/ and /en/
	hs_set_pll_option( 'rewrite', true );
	hs_set_pll_option( 'browser', false );
	hs_set_pll_option( 'media_support', false );
	hs_set_pll_option( 'post_types', array( 'page', 'post' ) );
	hs_save_pll_options();
} else {
	hs_log( '[import] Polylang is not active — pages will be created in one language only' );
}

/* ----------------------------------------------------------------- images */

require_once ABSPATH . 'wp-admin/includes/image.php';

function hs_attachment_by_path( $absolute_path ) {
	$uploads = wp_upload_dir();
	$relative = ltrim( str_replace( $uploads['basedir'], '', $absolute_path ), '/' );
	$query = new WP_Query(
		array(
			'post_type'      => 'attachment',
			'post_status'    => 'inherit',
			'meta_key'       => '_wp_attached_file',
			'meta_value'     => $relative,
			'posts_per_page' => 1,
			'fields'         => 'ids',
			'no_found_rows'  => true,
		)
	);
	return empty( $query->posts ) ? 0 : (int) $query->posts[0];
}

function hs_import_images( $dir ) {
	$map = array();
	if ( ! is_dir( $dir ) ) {
		hs_log( '[import] no image folder at ' . $dir );
		return $map;
	}

	$uploads    = wp_upload_dir();
	$target_dir = trailingslashit( $uploads['basedir'] ) . 'happy-shot';
	$target_url = trailingslashit( $uploads['baseurl'] ) . 'happy-shot';
	wp_mkdir_p( $target_dir );

	$files = array();
	foreach ( (array) scandir( $dir ) as $entry ) {
		if ( preg_match( '/\.(jpe?g|png|webp)$/i', $entry ) ) {
			$files[] = $dir . '/' . $entry;
		}
	}
	sort( $files );

	foreach ( $files as $file ) {
		$name = basename( $file );
		$dest = $target_dir . '/' . $name;

		if ( ! file_exists( $dest ) ) {
			copy( $file, $dest );
		}

		$attachment_id = hs_attachment_by_path( $dest );
		if ( ! $attachment_id ) {
			$type = wp_check_filetype( $name );
			$attachment_id = wp_insert_attachment(
				array(
					'post_mime_type' => $type['type'] ? $type['type'] : 'image/jpeg',
					'post_title'     => ucwords( str_replace( array( '-', '_' ), ' ', pathinfo( $name, PATHINFO_FILENAME ) ) ),
					'post_content'   => '',
					'post_status'    => 'inherit',
				),
				$dest
			);
			if ( is_wp_error( $attachment_id ) ) {
				hs_log( '[import] could not import ' . $name );
				continue;
			}
			$metadata = wp_generate_attachment_metadata( $attachment_id, $dest );
			wp_update_attachment_metadata( $attachment_id, $metadata );
		}

		$map[ $name ] = array(
			'id'  => (int) $attachment_id,
			'url' => $target_url . '/' . $name,
		);
	}

	hs_log( '[import] media library: ' . count( $map ) . ' images' );
	return $map;
}

$image_map = hs_import_images( $hs_assets_dir );

/* ------------------------------------------------------------------ pages */

$astra_meta = array(
	'site-post-title'        => 'disabled',
	'ast-site-content-layout' => 'full-width-stretched',
	'site-content-style'     => 'unboxed',
	'site-sidebar-style'     => 'no-sidebar',
);

$page_map = array();
$created  = 0;

foreach ( $manifest['pages'] as $page ) {
	$ids = array();

	foreach ( $LANGS as $lang ) {
		$template_file = $hs_tpl_dir . '/' . $page['template'][ $lang ];
		if ( ! file_exists( $template_file ) ) {
			hs_log( '[import] missing template ' . $template_file );
			continue;
		}

		/* sanitize_title() percent-encodes non-ASCII characters, which is how
		   WordPress stores Persian slugs — writing the raw text would never
		   resolve. */
		$slug = sanitize_title( $page['slug'][ $lang ] );

		$args = array(
			'post_type'    => 'page',
			'post_status'  => 'publish',
			'post_title'   => $page['title'][ $lang ],
			'post_name'    => $slug,
			'post_content' => '',
			'menu_order'   => (int) $page['order'],
		);
		if ( ! empty( $page['parent'] ) && ! empty( $page_map[ $lang ][ $page['parent'] ] ) ) {
			$args['post_parent'] = (int) $page_map[ $lang ][ $page['parent'] ];
		}

		$existing = hs_find_page( $page['key'], $lang );
		if ( $existing ) {
			$args['ID'] = $existing;
			$page_id    = wp_update_post( $args, true );
		} else {
			$page_id = wp_insert_post( $args, true );
			$created++;
		}

		if ( is_wp_error( $page_id ) || ! $page_id ) {
			hs_log( '[import] could not save ' . $page['key'] . ' (' . $lang . ')' );
			continue;
		}

		if ( function_exists( 'pll_set_post_language' ) ) {
			pll_set_post_language( $page_id, $lang );
		}

		/* Force the exact slug: wp_unique_post_slug() would otherwise append
		   "-2" when the other language happens to share it. */
		global $wpdb;
		$wpdb->update( $wpdb->posts, array( 'post_name' => $slug ), array( 'ID' => $page_id ) );
		clean_post_cache( $page_id );

		update_post_meta( $page_id, '_hs_key', $page['key'] );
		update_post_meta( $page_id, 'hs_meta_description', $page['meta'][ $lang ] );

		foreach ( $astra_meta as $meta_key => $meta_value ) {
			update_post_meta( $page_id, $meta_key, $meta_value );
		}

		/* Elementor Free content */
		$template = json_decode( file_get_contents( $template_file ), true );
		$content  = hs_substitute_images( $template['content'], $image_map );
		$content  = hs_resolve_form_shortcodes( $content );

		update_post_meta( $page_id, '_elementor_data', wp_slash( wp_json_encode( $content ) ) );
		update_post_meta( $page_id, '_elementor_edit_mode', 'builder' );
		update_post_meta( $page_id, '_elementor_template_type', 'wp-page' );
		update_post_meta( $page_id, '_elementor_version', defined( 'ELEMENTOR_VERSION' ) ? ELEMENTOR_VERSION : '3.0.0' );
		update_post_meta( $page_id, '_elementor_page_assets', array( 'styles' => array(), 'scripts' => array() ) );
		delete_post_meta( $page_id, '_elementor_css' );
		delete_post_meta( $page_id, '_elementor_element_cache' );

		$ids[ $lang ]                     = $page_id;
		$page_map[ $lang ][ $page['key'] ] = $page_id;
	}

	/* Link the two language versions (Polylang translation group). */
	if ( count( $ids ) > 1 && function_exists( 'pll_save_post_translations' ) ) {
		pll_save_post_translations( $ids );
	}
}

hs_log( '[import] pages: ' . count( $page_map[ $DEFAULT_LANG ] ) . ' per language (' . $created . ' created)' );
update_option( 'hs_page_map', $page_map, false );

/* -------------------------------------------------------------- front page */

if ( ! empty( $page_map[ $DEFAULT_LANG ]['home'] ) ) {
	update_option( 'show_on_front', 'page' );
	update_option( 'page_on_front', (int) $page_map[ $DEFAULT_LANG ]['home'] );
	hs_log( '[import] front page set' );
}

/* Polylang derives the front page of every other language from the translation
   group, but the language objects are cached — drop the cache so /en/ serves
   the English home instead of the blog index. */
if ( function_exists( 'PLL' ) && PLL()->model ) {
	PLL()->model->clean_languages_cache();
}

/* ------------------------------------------------------------------ menus */

$theme_slug = get_option( 'stylesheet' );
$nav_order  = array( 'home', 'products', 'our-story', 'about-us', 'contact', 'distributor-partnership' );
$nav_menus  = array();

foreach ( $LANGS as $lang ) {
	$menu_name = 'Happy Shot — ' . strtoupper( $lang );
	$menu      = wp_get_nav_menu_object( $menu_name );

	if ( ! $menu ) {
		$menu_id = wp_create_nav_menu( $menu_name );
	} else {
		$menu_id = (int) $menu->term_id;
		foreach ( (array) wp_get_nav_menu_items( $menu_id ) as $item ) {
			wp_delete_post( $item->ID, true );
		}
	}
	if ( is_wp_error( $menu_id ) ) {
		continue;
	}

	foreach ( $manifest['pages'] as $page ) {
		if ( empty( $page['nav'] ) || ! in_array( $page['key'], $nav_order, true ) ) {
			continue;
		}
		if ( empty( $page_map[ $lang ][ $page['key'] ] ) ) {
			continue;
		}
		$classes = ! empty( $page['nav_cta'] ) ? 'hs-nav-cta' : '';
		wp_update_nav_menu_item(
			$menu_id,
			0,
			array(
				'menu-item-title'     => $manifest['nav'][ $lang ][ $page['nav'] ],
				'menu-item-object'    => 'page',
				'menu-item-object-id' => (int) $page_map[ $lang ][ $page['key'] ],
				'menu-item-type'      => 'post_type',
				'menu-item-status'    => 'publish',
				'menu-item-classes'   => $classes,
				'menu-item-position'  => (int) $page['order'],
			)
		);
	}

	/* Assign the menu to the primary location for this language. */
	if ( $lang === $DEFAULT_LANG ) {
		$locations                = (array) get_theme_mod( 'nav_menu_locations', array() );
		$locations['primary']     = $menu_id;
		set_theme_mod( 'nav_menu_locations', $locations );
	}
	$nav_menus[ $theme_slug ]['primary'][ $lang ] = $menu_id;
	hs_log( '[import] menu ready: ' . $menu_name );
}

hs_set_pll_option( 'nav_menus', $nav_menus );
hs_save_pll_options();

/* --------------------------------------------------------- footer widgets */

function hs_set_footer_widgets( $sidebars ) {
	$all          = get_option( 'sidebars_widgets', array() );
	$text_widgets = get_option( 'widget_text', array() );

	$numbers = array();
	foreach ( array_keys( (array) $text_widgets ) as $key ) {
		if ( is_int( $key ) ) {
			$numbers[] = $key;
		}
	}
	$next = $numbers ? max( $numbers ) + 1 : 2;

	foreach ( $sidebars as $sidebar => $blocks ) {
		// Drop the instances a previous run put here so re-importing stays clean.
		foreach ( (array) ( isset( $all[ $sidebar ] ) ? $all[ $sidebar ] : array() ) as $widget_id ) {
			if ( preg_match( '/^text-(\d+)$/', $widget_id, $matches ) ) {
				unset( $text_widgets[ (int) $matches[1] ] );
			}
		}

		$ids = array();
		foreach ( $blocks as $block ) {
			$text_widgets[ $next ] = array( 'title' => $block[0], 'text' => $block[1], 'filter' => true );
			$ids[]                 = 'text-' . $next;
			$next++;
		}
		$all[ $sidebar ] = $ids;
	}

	update_option( 'widget_text', $text_widgets );
	update_option( 'sidebars_widgets', $all );
}

hs_set_footer_widgets(
	array(
		'hs-footer-1'     => array( array( '', '[hs_footer_brand]' ) ),
		'hs-footer-2'     => array( array( '__PRODUCTS__', '[hs_footer_products]' ) ),
		'hs-footer-3'     => array( array( '__COMPANY__', '[hs_footer_company]' ) ),
		'hs-footer-4'     => array( array( '__CONTACT__', '[hs_footer_contact]' ) ),
		// Astra's own two footer areas stay empty: the theme renders the footer.
		'footer-widget-1' => array(),
		'footer-widget-2' => array(),
	)
);

/* Localised widget titles: the widget stores one title, so the theme swaps the
   three placeholder titles for the current language at render time. */

/* --------------------------------------------------------------- Elementor */

$kit_id = (int) get_option( 'elementor_active_kit' );
if ( $kit_id ) {
	$kit_settings = get_post_meta( $kit_id, '_elementor_page_settings', true );
	$kit_settings = is_array( $kit_settings ) ? $kit_settings : array();

	$kit_settings['system_colors'] = array(
		array( '_id' => 'primary', 'title' => 'Primary', 'color' => '#123D2D' ),
		array( '_id' => 'secondary', 'title' => 'Secondary', 'color' => '#557B54' ),
		array( '_id' => 'text', 'title' => 'Text', 'color' => '#18392D' ),
		array( '_id' => 'accent', 'title' => 'Accent', 'color' => '#C6A45C' ),
	);
	$kit_settings['system_typography'] = array(
		array( '_id' => 'primary', 'title' => 'Primary', 'typography_typography' => 'custom', 'typography_font_family' => 'Playfair Display', 'typography_font_weight' => '400' ),
		array( '_id' => 'secondary', 'title' => 'Secondary', 'typography_typography' => 'custom', 'typography_font_family' => 'Jost', 'typography_font_weight' => '400' ),
		array( '_id' => 'text', 'title' => 'Text', 'typography_typography' => 'custom', 'typography_font_family' => 'Jost', 'typography_font_weight' => '400' ),
		array( '_id' => 'accent', 'title' => 'Accent', 'typography_typography' => 'custom', 'typography_font_family' => 'Jost', 'typography_font_weight' => '500' ),
	);

	update_post_meta( $kit_id, '_elementor_page_settings', $kit_settings );
	delete_post_meta( $kit_id, '_elementor_css' );
	hs_log( '[import] Elementor kit palette + typography set' );
}

update_option( 'elementor_css_print_method', 'internal' );
update_option( 'elementor_container_width', 1240 );
update_option( 'elementor_disable_color_schemes', 'yes' );
update_option( 'elementor_disable_typography_schemes', 'yes' );

/* ------------------------------------------------------------------ Astra */

$mods     = get_option( 'theme_mods_astra', array() );
$settings = isset( $mods['astra-settings'] ) && is_array( $mods['astra-settings'] ) ? $mods['astra-settings'] : array();

$settings['site-content-width']     = 1240;
$settings['ast-header-break-point'] = 921;
$settings['footer-sml-layout']      = 'footer-sml-layout-1';

$mods['astra-settings'] = $settings;
update_option( 'theme_mods_astra', $mods );

/* Brand defaults stay empty on purpose — the owner fills them in the Customizer. */

hs_log( '[import] done' );
