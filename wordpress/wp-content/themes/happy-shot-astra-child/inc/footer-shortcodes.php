<?php
/**
 * Footer + cross-linking shortcodes.
 *
 * Polylang Free does not translate widgets, so the footer widgets hold these
 * shortcodes instead of fixed text: they render in the visitor's current
 * language and link to the translated pages. That keeps the footer bilingual
 * without Polylang Pro and without duplicating widgets.
 *
 * @package HappyShot
 */

defined( 'ABSPATH' ) || exit;

/**
 * URL of an imported page in the current language.
 *
 * @param string $key Importer key, e.g. "products" or "product-apple".
 * @return string
 */
function hs_page_url( $key ) {
	$map  = get_option( 'hs_page_map', array() );
	$lang = hs_current_lang();

	if ( ! empty( $map[ $lang ][ $key ] ) ) {
		$permalink = get_permalink( (int) $map[ $lang ][ $key ] );
		if ( $permalink ) {
			return $permalink;
		}
	}

	if ( function_exists( 'pll_home_url' ) ) {
		return pll_home_url( $lang );
	}
	return home_url( '/' );
}

/**
 * Localised UI strings used by the footer.
 *
 * @param string $key String key.
 * @return string
 */
function hs_string( $key ) {
	$strings = array(
		'products' => array( 'en' => 'Products', 'fa' => 'محصولات' ),
		'company'  => array( 'en' => 'Company', 'fa' => 'شرکت' ),
		'contact'  => array( 'en' => 'Contact', 'fa' => 'تماس' ),
		'note'     => array(
			'en' => 'A premium fermented carbonated beverage made with fruit and botanical ingredients. 250 ml glass bottle. No added sugar. No alcohol.',
			'fa' => 'نوشیدنی گازدار تخمیری پرمیوم، تهیه‌شده از میوه و ترکیبات گیاهی. بطری شیشه‌ای ۲۵۰ میلی‌لیتر. بدون شکر افزوده. بدون الکل.',
		),
	);
	$lang = hs_current_lang();
	return isset( $strings[ $key ][ $lang ] ) ? $strings[ $key ][ $lang ] : $strings[ $key ]['en'];
}

/**
 * Shortcode: [hs_footer_brand]
 *
 * @return string
 */
function hs_footer_brand_shortcode() {
	$name = get_bloginfo( 'name' );
	$note = hs_brand( 'hs_footer_note' );
	if ( '' === $note ) {
		$note = hs_string( 'note' );
	}

	return sprintf(
		'<div class="hs-footer-brand"><span class="hs-footer-brand__name">%1$s</span><p>%2$s</p>%3$s</div>',
		esc_html( $name ),
		esc_html( $note ),
		do_shortcode( '[hs_social_links]' )
	);
}
add_shortcode( 'hs_footer_brand', 'hs_footer_brand_shortcode' );

/**
 * Shortcode: [hs_footer_products] — all nine flavours, in the current language.
 *
 * @return string
 */
function hs_footer_products_shortcode() {
	$slugs = array( 'apple', 'grape', 'barberry', 'date', 'lemon-ginger', 'mint', 'rosemary', 'tarragon', 'coffee' );
	$items = '';

	foreach ( $slugs as $slug ) {
		$map = get_option( 'hs_page_map', array() );
		$id  = isset( $map[ hs_current_lang() ][ 'product-' . $slug ] ) ? (int) $map[ hs_current_lang() ][ 'product-' . $slug ] : 0;
		if ( ! $id ) {
			continue;
		}
		$items .= sprintf(
			'<li><a href="%1$s">%2$s</a></li>',
			esc_url( get_permalink( $id ) ),
			esc_html( get_the_title( $id ) )
		);
	}

	if ( '' === $items ) {
		return '';
	}
	return '<ul class="hs-footer-list">' . $items . '</ul>';
}
add_shortcode( 'hs_footer_products', 'hs_footer_products_shortcode' );

/**
 * Shortcode: [hs_footer_company]
 *
 * @return string
 */
function hs_footer_company_shortcode() {
	$links = array(
		'about-us'                => array( 'en' => 'About Us', 'fa' => 'درباره ما' ),
		'our-story'               => array( 'en' => 'Our Story', 'fa' => 'داستان ما' ),
		'distributor-partnership' => array( 'en' => 'Distributor Partnership', 'fa' => 'همکاری در پخش' ),
		'contact'                 => array( 'en' => 'Contact Us', 'fa' => 'تماس با ما' ),
	);
	$lang  = hs_current_lang();
	$items = '';

	foreach ( $links as $key => $label ) {
		$items .= sprintf(
			'<li><a href="%1$s">%2$s</a></li>',
			esc_url( hs_page_url( $key ) ),
			esc_html( $label[ $lang ] ?? $label['en'] )
		);
	}

	return '<ul class="hs-footer-list">' . $items . '</ul>';
}
add_shortcode( 'hs_footer_company', 'hs_footer_company_shortcode' );

/**
 * Shortcode: [hs_footer_contact]
 *
 * @return string
 */
function hs_footer_contact_shortcode() {
	$details = do_shortcode( '[hs_contact_details]' );
	$social  = do_shortcode( '[hs_social_links]' );

	if ( '' === $details && '' === $social ) {
		// Nothing configured yet: point the owner to the Customizer instead of
		// leaving an empty column.
		return '<p class="hs-footer-hint">' . esc_html__( 'Contact details are added under Appearance → Customize → Happy Shot — Brand Details.', 'happy-shot' ) . '</p>';
	}

	return $details . $social;
}
add_shortcode( 'hs_footer_contact', 'hs_footer_contact_shortcode' );

/**
 * Shortcode: [hs_form type="contact"|"distributor"]
 *
 * Prints the Fluent Forms form created by the setup importer. Lets a page keep
 * working if the forms are re-created and their IDs change.
 *
 * @param array $atts Shortcode attributes.
 * @return string
 */
function hs_form_shortcode( $atts ) {
	$atts = shortcode_atts(
		array(
			'type' => 'contact',
			'id'   => '',
		),
		$atts,
		'hs_form'
	);

	$id = (int) $atts['id'];
	if ( ! $id ) {
		$forms = get_option( 'hs_forms', array() );
		$id    = isset( $forms[ $atts['type'] ] ) ? (int) $forms[ $atts['type'] ] : 0;
	}

	if ( ! $id || ! shortcode_exists( 'fluentform' ) ) {
		return '';
	}

	return do_shortcode( '[fluentform id="' . $id . '"]' );
}
add_shortcode( 'hs_form', 'hs_form_shortcode' );

/**
 * Swap the placeholder footer widget titles for localised ones.
 *
 * @param string $title Widget title.
 * @return string
 */
function hs_localize_widget_titles( $title ) {
	$map = array(
		'__PRODUCTS__' => hs_string( 'products' ),
		'__COMPANY__'  => hs_string( 'company' ),
		'__CONTACT__'  => hs_string( 'contact' ),
	);
	return isset( $map[ $title ] ) ? $map[ $title ] : $title;
}
add_filter( 'widget_title', 'hs_localize_widget_titles' );
