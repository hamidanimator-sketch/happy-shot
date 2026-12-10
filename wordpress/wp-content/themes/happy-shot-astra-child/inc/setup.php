<?php
/**
 * Theme supports, image sizes and small template helpers.
 *
 * @package HappyShot
 */

defined( 'ABSPATH' ) || exit;

/**
 * Register theme features.
 */
function hs_theme_setup() {
	load_child_theme_textdomain( 'happy-shot', HS_DIR . '/languages' );

	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support(
		'custom-logo',
		array(
			'height'      => 80,
			'width'       => 320,
			'flex-height' => true,
			'flex-width'  => true,
		)
	);
	add_theme_support(
		'html5',
		array( 'search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script' )
	);

	add_image_size( 'hs-card', 900, 1200, true );
	add_image_size( 'hs-wide', 1800, 1012, true );
}
add_action( 'after_setup_theme', 'hs_theme_setup' );

/**
 * Footer widget areas — four columns rendered by inc/footer.php.
 *
 * Astra's own footer areas are limited to two by default; these keep the
 * footer fully editable under Appearance → Widgets without Elementor Pro.
 */
function hs_register_footer_widgets() {
	$columns = array(
		1 => __( 'Happy Shot Footer — Brand', 'happy-shot' ),
		2 => __( 'Happy Shot Footer — Products', 'happy-shot' ),
		3 => __( 'Happy Shot Footer — Company', 'happy-shot' ),
		4 => __( 'Happy Shot Footer — Contact', 'happy-shot' ),
	);

	foreach ( $columns as $index => $name ) {
		register_sidebar(
			array(
				'name'          => $name,
				'id'            => 'hs-footer-' . $index,
				'description'   => __( 'Footer column. Shown in the site footer.', 'happy-shot' ),
				'before_widget' => '<div id="%1$s" class="widget %2$s">',
				'after_widget'  => '</div>',
				'before_title'  => '<h2 class="widget-title">',
				'after_title'   => '</h2>',
			)
		);
	}
}
add_action( 'widgets_init', 'hs_register_footer_widgets' );

/**
 * Is the current request a right-to-left language page?
 *
 * Polylang (and WordPress itself, for fa_IR) sets is_rtl() — this helper only
 * exists so templates can branch without repeating the global check.
 *
 * @return bool
 */
function hs_is_rtl() {
	return function_exists( 'is_rtl' ) && is_rtl();
}

/**
 * Current language slug ("fa" / "en"), or "" when Polylang is inactive.
 *
 * @return string
 */
function hs_current_lang() {
	if ( function_exists( 'pll_current_language' ) ) {
		$slug = pll_current_language( 'slug' );
		if ( $slug ) {
			return $slug;
		}
	}
	return hs_is_rtl() ? 'fa' : 'en';
}
