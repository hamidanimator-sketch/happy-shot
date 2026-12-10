#!/bin/sh
# Happy Shot — sandbox bootstrap (runs once in the wp-cli container).
#
# Installs WordPress, the free plugin stack and the Happy Shot child theme, then
# hands over to wordpress/setup/import-site.php for all content. Safe to re-run:
# every step is idempotent.
set -eu

cd /var/www/html

echo "[bootstrap] waiting for WordPress core files…"
i=0
while [ ! -f wp-includes/version.php ]; do
	i=$((i + 1))
	[ "$i" -gt 90 ] && { echo "[bootstrap] core files never appeared"; exit 1; }
	sleep 2
done

echo "[bootstrap] waiting for wp-config.php…"
i=0
while [ ! -f wp-config.php ]; do
	i=$((i + 1))
	[ "$i" -gt 60 ] && { echo "[bootstrap] wp-config.php missing"; exit 1; }
	sleep 2
done

wp_cli() {
	wp --path=/var/www/html "$@"
}

if ! wp_cli core is-installed 2>/dev/null; then
	echo "[bootstrap] installing WordPress at $HS_SITE_URL"
	wp_cli core install \
		--url="$HS_SITE_URL" \
		--title="Happy Shot" \
		--admin_user="${HS_ADMIN_USER:-admin}" \
		--admin_password="${HS_ADMIN_PASSWORD:-happyshot}" \
		--admin_email="${HS_ADMIN_EMAIL:-admin@example.com}" \
		--skip-email
fi

echo "[bootstrap] site basics"
wp_cli option update blogdescription "Natural Fermentation. Pure Refreshment." >/dev/null
wp_cli option update timezone_string "Asia/Tehran" >/dev/null
wp_cli option update date_format "Y/m/d" >/dev/null
wp_cli option update default_comment_status closed >/dev/null
wp_cli option update default_ping_status closed >/dev/null
wp_cli rewrite structure '/%postname%/' >/dev/null

echo "[bootstrap] Persian admin language"
wp_cli language core install fa_IR >/dev/null 2>&1 || true
wp_cli site switch-language fa_IR >/dev/null 2>&1 || true

echo "[bootstrap] theme + plugins (all free)"
wp_cli theme install astra >/dev/null 2>&1 || true
wp_cli plugin install elementor polylang fluentform >/dev/null 2>&1 || true
wp_cli theme activate happy-shot-astra-child
wp_cli plugin activate elementor polylang fluentform

echo "[bootstrap] sandbox URL shim (mu-plugin)"
mkdir -p wp-content/mu-plugins
cp /sandbox/sandbox-urls.php wp-content/mu-plugins/hs-sandbox-urls.php

echo "[bootstrap] importing forms"
wp_cli eval-file /hs/setup/import-forms.php

echo "[bootstrap] importing content"
wp_cli eval-file /hs/setup/import-site.php

echo "[bootstrap] flush"
wp_cli rewrite flush --hard >/dev/null
wp_cli cache flush >/dev/null 2>&1 || true
wp_cli elementor flush-css >/dev/null 2>&1 || true

echo "[bootstrap] done"
