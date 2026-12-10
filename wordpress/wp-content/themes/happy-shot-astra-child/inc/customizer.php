<?php
/**
 * Brand details in the WordPress Customizer + the shortcodes that print them.
 *
 * Everything here is a *placeholder* until the owner fills it in: the theme
 * never invents an address, a phone number or a social account.
 *
 * @package HappyShot
 */

defined( 'ABSPATH' ) || exit;

/**
 * Default (empty) values for every brand setting.
 *
 * @return array<string,string>
 */
function hs_brand_defaults() {
	return array(
		'hs_contact_email'      => '',
		'hs_contact_phone'      => '',
		'hs_contact_address'    => '',
		'hs_distributor_email'  => '',
		'hs_social_instagram'   => '',
		'hs_social_linkedin'    => '',
		'hs_social_telegram'    => '',
		'hs_social_whatsapp'    => '',
		'hs_footer_note'        => '',
	);
}

/**
 * Register the "Happy Shot — Brand Details" Customizer panel.
 *
 * @param WP_Customize_Manager $wp_customize Customizer instance.
 */
function hs_customize_register( $wp_customize ) {
	$wp_customize->add_section(
		'hs_brand',
		array(
			'title'       => __( 'Happy Shot — Brand Details', 'happy-shot' ),
			'priority'    => 30,
			'description' => __( 'Contact details and social profiles printed in the footer. Leave a field empty to hide it.', 'happy-shot' ),
		)
	);

	$fields = array(
		'hs_contact_email'     => array( __( 'Contact email', 'happy-shot' ), 'email' ),
		'hs_contact_phone'     => array( __( 'Contact phone', 'happy-shot' ), 'text' ),
		'hs_contact_address'   => array( __( 'Address', 'happy-shot' ), 'textarea' ),
		'hs_distributor_email' => array( __( 'Distributor inquiry email', 'happy-shot' ), 'email' ),
		'hs_social_instagram'  => array( __( 'Instagram URL', 'happy-shot' ), 'url' ),
		'hs_social_linkedin'   => array( __( 'LinkedIn URL', 'happy-shot' ), 'url' ),
		'hs_social_telegram'   => array( __( 'Telegram URL', 'happy-shot' ), 'url' ),
		'hs_social_whatsapp'   => array( __( 'WhatsApp URL', 'happy-shot' ), 'url' ),
		'hs_footer_note'       => array( __( 'Short brand note for the footer', 'happy-shot' ), 'textarea' ),
	);

	$defaults = hs_brand_defaults();

	foreach ( $fields as $key => $field ) {
		$wp_customize->add_setting(
			$key,
			array(
				'default'           => $defaults[ $key ],
				'sanitize_callback' => 'url' === $field[1] ? 'esc_url_raw' : ( 'email' === $field[1] ? 'sanitize_email' : 'sanitize_textarea_field' ),
				'transport'         => 'refresh',
			)
		);
		$wp_customize->add_control(
			$key,
			array(
				'label'   => $field[0],
				'section' => 'hs_brand',
				'type'    => 'url' === $field[1] ? 'url' : ( 'textarea' === $field[1] ? 'textarea' : 'text' ),
			)
		);
	}
}
add_action( 'customize_register', 'hs_customize_register' );

/**
 * Read a brand setting.
 *
 * @param string $key Setting key.
 * @return string
 */
function hs_brand( $key ) {
	$defaults = hs_brand_defaults();
	return trim( (string) get_theme_mod( $key, isset( $defaults[ $key ] ) ? $defaults[ $key ] : '' ) );
}

/**
 * Shortcode: [hs_contact_details]
 *
 * Prints only the details the owner actually filled in.
 *
 * @return string
 */
function hs_contact_details_shortcode() {
	$rows = array();

	$address = hs_brand( 'hs_contact_address' );
	if ( '' !== $address ) {
		$rows[] = '<li class="hs-contact__row"><span class="hs-contact__label">' . esc_html__( 'Address', 'happy-shot' ) . '</span><span class="hs-contact__value">' . nl2br( esc_html( $address ) ) . '</span></li>';
	}

	$phone = hs_brand( 'hs_contact_phone' );
	if ( '' !== $phone ) {
		$rows[] = '<li class="hs-contact__row"><span class="hs-contact__label">' . esc_html__( 'Phone', 'happy-shot' ) . '</span><a class="hs-contact__value" href="tel:' . esc_attr( preg_replace( '/[^0-9+]/', '', $phone ) ) . '">' . esc_html( $phone ) . '</a></li>';
	}

	$email = hs_brand( 'hs_contact_email' );
	if ( '' !== $email ) {
		$rows[] = '<li class="hs-contact__row"><span class="hs-contact__label">' . esc_html__( 'Email', 'happy-shot' ) . '</span><a class="hs-contact__value" href="mailto:' . esc_attr( $email ) . '">' . esc_html( $email ) . '</a></li>';
	}

	if ( empty( $rows ) ) {
		return '';
	}

	return '<ul class="hs-contact">' . implode( '', $rows ) . '</ul>';
}
add_shortcode( 'hs_contact_details', 'hs_contact_details_shortcode' );

/**
 * Shortcode: [hs_social_links]
 *
 * @return string
 */
function hs_social_links_shortcode() {
	$networks = array(
		'hs_social_instagram' => 'Instagram',
		'hs_social_linkedin'  => 'LinkedIn',
		'hs_social_telegram'  => 'Telegram',
		'hs_social_whatsapp'  => 'WhatsApp',
	);

	$links = array();
	foreach ( $networks as $key => $label ) {
		$url = hs_brand( $key );
		if ( '' === $url ) {
			continue;
		}
		$links[] = sprintf(
			'<a class="hs-social__link" href="%1$s" target="_blank" rel="noopener noreferrer">%2$s</a>',
			esc_url( $url ),
			esc_html( $label )
		);
	}

	if ( empty( $links ) ) {
		return '';
	}

	return '<div class="hs-social">' . implode( '', $links ) . '</div>';
}
add_shortcode( 'hs_social_links', 'hs_social_links_shortcode' );

/**
 * Shortcode: [hs_distributor_email] — used by the Fluent Forms notification note.
 *
 * @return string
 */
function hs_distributor_email_shortcode() {
	return esc_html( hs_brand( 'hs_distributor_email' ) );
}
add_shortcode( 'hs_distributor_email', 'hs_distributor_email_shortcode' );
