<?php
/**
 * Language switcher (Polylang Free).
 *
 * The switcher is injected into the primary menu and is also available as the
 * shortcode [hs_language_switcher] so it can be placed in the Astra footer
 * widgets or inside an Elementor page.
 *
 * Polylang Free translates the *menu location* per language, so the menu the
 * visitor sees is already the right one; we only add the switcher itself.
 *
 * @package HappyShot
 */

defined( 'ABSPATH' ) || exit;

/**
 * Display labels for the two site languages.
 *
 * @return array<string,string>
 */
function hs_language_labels() {
	return array(
		'fa' => 'فارسی',
		'en' => 'EN',
	);
}

/**
 * Build the "فارسی | EN" switcher markup.
 *
 * Switching keeps the visitor on the translated version of the current page
 * because Polylang resolves the URL of the current object for each language.
 *
 * @param string $extra_class Optional wrapper class.
 * @return string
 */
function hs_language_switcher( $extra_class = '' ) {
	if ( ! function_exists( 'pll_the_languages' ) ) {
		return '';
	}

	$languages = pll_the_languages(
		array(
			'raw'                   => 1,
			'hide_if_empty'         => 0,
			'hide_if_no_translation' => 0,
			'display_names_as'      => 'slug',
		)
	);

	if ( empty( $languages ) || ! is_array( $languages ) ) {
		return '';
	}

	$labels = hs_language_labels();
	$parts  = array();

	foreach ( $languages as $language ) {
		$slug  = isset( $language['slug'] ) ? $language['slug'] : '';
		$label = isset( $labels[ $slug ] ) ? $labels[ $slug ] : strtoupper( $slug );
		$locale = isset( $language['locale'] ) ? $language['locale'] : $slug;

		if ( ! empty( $language['current_lang'] ) ) {
			$parts[] = sprintf(
				'<span class="hs-lang__item is-active" aria-current="true" lang="%1$s">%2$s</span>',
				esc_attr( $locale ),
				esc_html( $label )
			);
		} else {
			$parts[] = sprintf(
				'<a class="hs-lang__item" href="%1$s" hreflang="%2$s" lang="%3$s">%4$s</a>',
				esc_url( $language['url'] ),
				esc_attr( $slug ),
				esc_attr( $locale ),
				esc_html( $label )
			);
		}
	}

	if ( count( $parts ) < 2 ) {
		return '';
	}

	return sprintf(
		'<nav class="hs-lang %1$s" aria-label="%2$s">%3$s</nav>',
		esc_attr( $extra_class ),
		esc_attr__( 'Language', 'happy-shot' ),
		implode( '<span class="hs-lang__sep" aria-hidden="true">|</span>', $parts )
	);
}

/**
 * Shortcode: [hs_language_switcher]
 *
 * @return string
 */
function hs_language_switcher_shortcode() {
	return hs_language_switcher( 'hs-lang--inline' );
}
add_shortcode( 'hs_language_switcher', 'hs_language_switcher_shortcode' );

/**
 * Append the switcher to the primary navigation.
 *
 * @param string   $items Menu items markup.
 * @param stdClass $args  Menu arguments.
 * @return string
 */
function hs_append_language_switcher( $items, $args ) {
	if ( is_admin() || empty( $args->theme_location ) ) {
		return $items;
	}

	if ( 'primary' !== $args->theme_location ) {
		return $items;
	}

	$switcher = hs_language_switcher( 'hs-lang--menu' );

	if ( ! $switcher ) {
		return $items;
	}

	return $items . '<li class="menu-item hs-lang-menu-item">' . $switcher . '</li>';
}
add_filter( 'wp_nav_menu_items', 'hs_append_language_switcher', 10, 2 );
