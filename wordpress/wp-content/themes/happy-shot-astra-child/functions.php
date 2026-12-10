<?php
/**
 * Happy Shot — Astra child theme bootstrap.
 *
 * Bilingual premium beverage brand theme for Astra Free + Elementor Free +
 * Polylang Free. No Elementor Pro features are used anywhere.
 *
 * @package HappyShot
 */

defined( 'ABSPATH' ) || exit;

define( 'HS_VERSION', '1.0.0' );
define( 'HS_DIR', get_stylesheet_directory() );
define( 'HS_URI', get_stylesheet_directory_uri() );

require_once HS_DIR . '/inc/setup.php';
require_once HS_DIR . '/inc/enqueue.php';
require_once HS_DIR . '/inc/language.php';
require_once HS_DIR . '/inc/customizer.php';
require_once HS_DIR . '/inc/elementor.php';
require_once HS_DIR . '/inc/footer-shortcodes.php';
require_once HS_DIR . '/inc/footer.php';
require_once HS_DIR . '/inc/seo.php';
