<?php
/**
 * Elementor Free integration.
 *
 * The theme only *registers* the self-hosted families so the owner can pick
 * them in Elementor's typography controls, and makes sure Elementor never
 * reaches out to the Google Fonts CDN.
 *
 * @package HappyShot
 */

defined( 'ABSPATH' ) || exit;

/**
 * Add a font group for the brand's self-hosted families.
 *
 * @param array $groups Existing groups.
 * @return array
 */
function hs_elementor_font_groups( $groups ) {
	$groups['happy-shot'] = __( 'Happy Shot (self-hosted)', 'happy-shot' );
	return $groups;
}
add_filter( 'elementor/fonts/groups', 'hs_elementor_font_groups' );

/**
 * Register the families so they appear in Elementor's font dropdowns.
 *
 * @param array $fonts Extra fonts.
 * @return array
 */
function hs_elementor_additional_fonts( $fonts ) {
	$fonts['Playfair Display'] = 'happy-shot';
	$fonts['Jost']             = 'happy-shot';
	$fonts['Vazirmatn']        = 'happy-shot';
	return $fonts;
}
add_filter( 'elementor/fonts/additional_fonts', 'hs_elementor_additional_fonts' );

/**
 * Never load Google Fonts from the CDN (blocked or slow inside Iran).
 */
add_filter( 'elementor/frontend/print_google_fonts', '__return_false' );

/**
 * Elementor should use the theme's content width.
 *
 * @param int $width Default width.
 * @return int
 */
function hs_elementor_container_width( $width ) {
	return 1240;
}
add_filter( 'elementor/frontend/container_width', 'hs_elementor_container_width' );
