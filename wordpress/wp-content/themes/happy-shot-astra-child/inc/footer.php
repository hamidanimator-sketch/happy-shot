<?php
/**
 * Footer.
 *
 * Astra 4's footer builder needs a lot of theme-mod plumbing for a four column
 * editorial footer, so the child theme renders the markup itself and keeps
 * Astra's own widget areas (footer-widget-1 … footer-widget-4) as the editable
 * content source: Appearance → Widgets still drives every column.
 *
 * @package HappyShot
 */

defined( 'ABSPATH' ) || exit;

/**
 * Localised copyright line.
 *
 * @return string
 */
function hs_copyright_text() {
	$note = hs_brand( 'hs_footer_note' );
	unset( $note ); // Footer note is printed by the brand widget, not here.

	if ( 'fa' === hs_current_lang() ) {
		return '© ۲۰۲۶ هپی‌شات — کارمان اردشیر کوشا. تمام حقوق محفوظ است.';
	}
	return '© 2026 Happy Shot — Karman Ardeshir Kousha. All rights reserved.';
}

/**
 * Print the site footer.
 */
function hs_render_footer() {
	?>
	<footer class="site-footer hs-footer" id="colophon">
		<div class="hs-footer__inner">
			<?php for ( $i = 1; $i <= 4; $i++ ) : ?>
				<div class="hs-footer__col hs-footer__col--<?php echo esc_attr( $i ); ?>">
					<?php
					if ( is_active_sidebar( 'hs-footer-' . $i ) ) {
						dynamic_sidebar( 'hs-footer-' . $i );
					}
					?>
				</div>
			<?php endfor; ?>
		</div>

		<div class="hs-footer__bottom">
			<div class="hs-footer__bottom-inner">
				<p class="hs-footer__copy"><?php echo esc_html( hs_copyright_text() ); ?></p>
				<div class="hs-footer__lang"><?php echo do_shortcode( '[hs_language_switcher]' ); ?></div>
			</div>
		</div>
	</footer>
	<?php
}

/**
 * Swap Astra's footer markup for ours.
 *
 * Astra hooks its own footer markup late, so this runs right before the footer
 * is printed instead of on `wp`.
 */
function hs_swap_footer_markup() {
	if ( is_admin() ) {
		return;
	}
	remove_action( 'astra_footer', 'astra_footer_markup' );
	remove_action( 'astra_footer', 'astra_footer_markup', 10 );
	add_action( 'astra_footer', 'hs_render_footer', 5 );
}
add_action( 'astra_footer_before', 'hs_swap_footer_markup', 1 );
