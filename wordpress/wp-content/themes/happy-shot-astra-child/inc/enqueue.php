<?php
/**
 * Front-end assets.
 *
 * Fonts are self-hosted on purpose: Google Fonts' CDN is frequently blocked or
 * slow for visitors inside Iran, so the theme never calls it.
 *
 * @package HappyShot
 */

defined( 'ABSPATH' ) || exit;

/**
 * Enqueue the child theme styles and the (tiny, dependency free) script.
 */
function hs_enqueue_assets() {
	wp_enqueue_style( 'hs-fonts', HS_URI . '/assets/css/fonts.css', array(), HS_VERSION );
	wp_enqueue_style( 'hs-style', HS_URI . '/assets/css/happy-shot.css', array( 'hs-fonts' ), HS_VERSION );

	// The RTL file only adds Persian refinements, so it is layered on top of the
	// shared design system instead of replacing it.
	if ( is_rtl() ) {
		wp_enqueue_style( 'hs-style-rtl', HS_URI . '/assets/css/happy-shot-rtl.css', array( 'hs-style' ), HS_VERSION );
	}

	wp_enqueue_script( 'hs-site', HS_URI . '/assets/js/happy-shot.js', array(), HS_VERSION, true );
}
add_action( 'wp_enqueue_scripts', 'hs_enqueue_assets', 20 );

/**
 * Preload the two headline faces to avoid a flash of fallback type.
 */
function hs_preload_fonts() {
	$fonts = array(
		'PlayfairDisplay-Variable.woff2',
		'Vazirmatn-Variable.woff2',
	);
	foreach ( $fonts as $font ) {
		printf(
			'<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' . "\n",
			esc_url( HS_URI . '/assets/fonts/' . $font )
		);
	}
}
add_action( 'wp_head', 'hs_preload_fonts', 1 );
