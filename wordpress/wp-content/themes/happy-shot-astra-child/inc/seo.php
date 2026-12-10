<?php
/**
 * SEO essentials without a plugin: meta description per language, Open Graph
 * tags, canonical links and a small Organization schema.
 *
 * Polylang Free already prints the hreflang alternates, and WordPress core
 * prints the XML sitemap, so both are left to them.
 *
 * @package HappyShot
 */

defined( 'ABSPATH' ) || exit;

/**
 * Meta description for the current page.
 *
 * @return string
 */
function hs_meta_description() {
	if ( is_singular() ) {
		$custom = get_post_meta( get_queried_object_id(), 'hs_meta_description', true );
		if ( $custom ) {
			return $custom;
		}
		$excerpt = get_the_excerpt( get_queried_object_id() );
		if ( $excerpt ) {
			return wp_strip_all_tags( $excerpt );
		}
	}
	return get_bloginfo( 'description' );
}

/**
 * Print description, Open Graph and canonical tags.
 */
function hs_print_seo_tags() {
	$description = hs_meta_description();
	$title       = wp_get_document_title();
	$url         = is_singular() ? get_permalink( get_queried_object_id() ) : home_url( add_query_arg( array(), $GLOBALS['wp']->request ) );

	printf( '<meta name="description" content="%s">' . "\n", esc_attr( wp_strip_all_tags( $description ) ) );
	printf( '<link rel="canonical" href="%s">' . "\n", esc_url( $url ) );
	printf( '<meta property="og:type" content="%s">' . "\n", is_singular() ? 'article' : 'website' );
	printf( '<meta property="og:site_name" content="%s">' . "\n", esc_attr( get_bloginfo( 'name' ) ) );
	printf( '<meta property="og:title" content="%s">' . "\n", esc_attr( $title ) );
	printf( '<meta property="og:description" content="%s">' . "\n", esc_attr( wp_strip_all_tags( $description ) ) );
	printf( '<meta property="og:url" content="%s">' . "\n", esc_url( $url ) );
	printf( '<meta property="og:locale" content="%s">' . "\n", esc_attr( str_replace( '-', '_', get_locale() ) ) );

	if ( is_singular() && has_post_thumbnail( get_queried_object_id() ) ) {
		$image = wp_get_attachment_image_url( get_post_thumbnail_id( get_queried_object_id() ), 'hs-wide' );
		if ( $image ) {
			printf( '<meta property="og:image" content="%s">' . "\n", esc_url( $image ) );
		}
	}
}
add_action( 'wp_head', 'hs_print_seo_tags', 2 );

/**
 * Organization schema on the front page.
 */
function hs_print_schema() {
	if ( ! is_front_page() ) {
		return;
	}

	$schema = array(
		'@context' => 'https://schema.org',
		'@type'    => 'Organization',
		'name'     => 'Happy Shot',
		'legalName' => 'Karman Ardeshir Kousha',
		'url'      => home_url( '/' ),
		'description' => get_bloginfo( 'description' ),
		'brand'    => array(
			'@type' => 'Brand',
			'name'  => 'Happy Shot',
		),
	);

	echo '<script type="application/ld+json">' . wp_json_encode( $schema ) . '</script>' . "\n";
}
add_action( 'wp_head', 'hs_print_schema', 3 );

/**
 * Meta description field in the page editor (no SEO plugin required).
 */
function hs_add_meta_box() {
	add_meta_box(
		'hs_meta_description',
		__( 'SEO description', 'happy-shot' ),
		'hs_meta_box_render',
		array( 'page', 'post' ),
		'side',
		'default'
	);
}
add_action( 'add_meta_boxes', 'hs_add_meta_box' );

/**
 * Render the meta box.
 *
 * @param WP_Post $post Current post.
 */
function hs_meta_box_render( $post ) {
	wp_nonce_field( 'hs_save_meta', 'hs_meta_nonce' );
	$value = get_post_meta( $post->ID, 'hs_meta_description', true );
	printf(
		'<textarea name="hs_meta_description" rows="4" style="width:100%%" placeholder="%s">%s</textarea>',
		esc_attr__( 'One or two sentences for search results.', 'happy-shot' ),
		esc_textarea( $value )
	);
}

/**
 * Save the meta box.
 *
 * @param int $post_id Post ID.
 */
function hs_save_meta_box( $post_id ) {
	if ( ! isset( $_POST['hs_meta_nonce'] ) || ! wp_verify_nonce( sanitize_key( $_POST['hs_meta_nonce'] ), 'hs_save_meta' ) ) {
		return;
	}
	if ( defined( 'DOING_AUTOSAVE' ) && DOING_AUTOSAVE ) {
		return;
	}
	if ( ! current_user_can( 'edit_post', $post_id ) ) {
		return;
	}
	$value = isset( $_POST['hs_meta_description'] ) ? sanitize_textarea_field( wp_unslash( $_POST['hs_meta_description'] ) ) : '';
	if ( '' === $value ) {
		delete_post_meta( $post_id, 'hs_meta_description' );
	} else {
		update_post_meta( $post_id, 'hs_meta_description', $value );
	}
}
add_action( 'save_post', 'hs_save_meta_box' );
