<?php
/**
 * Plugin Name: Happy Shot — sandbox URL shim
 * Description: Sandbox only. The Base44 preview proxy forwards requests with a sandbox Host header (3000-<sandbox id>.e2b.app) and no X-Forwarded-* headers, while the browser sits on the public preview origin. WordPress would then redirect to the public origin on every request, which loops. This shim makes WordPress see the public origin as its own host. Never shipped to hosting.
 */

defined( 'ABSPATH' ) || exit;

$hs_site_url = getenv( 'HS_SITE_URL' );
$hs_public   = $hs_site_url ? wp_parse_url( $hs_site_url, PHP_URL_HOST ) : '';

if ( $hs_public && ! empty( $_SERVER['HTTP_HOST'] ) && $hs_public !== $_SERVER['HTTP_HOST'] ) {
	$_SERVER['HTTP_HOST']       = $hs_public;
	$_SERVER['SERVER_NAME']     = $hs_public;
	$_SERVER['SERVER_PORT']     = '443';
	$_SERVER['HTTPS']           = 'on';
	$_SERVER['REQUEST_SCHEME']  = 'https';
}

// Keep the front page reachable at /fa/ and /en/ even if Polylang's canonical
// check disagrees about the requested path.
add_filter( 'pll_check_canonical_url', '__return_false' );
