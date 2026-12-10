/*!
 * Happy Shot — minimal front-end behaviour.
 * No libraries, no build step. ~1 KB.
 */
(function () {
	'use strict';

	var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

	/* Header elevation once the page is scrolled. */
	function headerScroll() {
		var header = document.querySelector('.site-header');
		if (!header) {
			return;
		}
		var update = function () {
			header.classList.toggle('hs-header--scrolled', window.scrollY > 24);
		};
		update();
		window.addEventListener('scroll', update, { passive: true });
	}

	/* Quiet reveal for sections marked .hs-reveal. */
	function reveal() {
		var items = document.querySelectorAll('.hs-reveal');
		if (!items.length) {
			return;
		}
		if (reduceMotion || !('IntersectionObserver' in window)) {
			for (var i = 0; i < items.length; i++) {
				items[i].classList.add('is-in');
			}
			return;
		}
		var observer = new IntersectionObserver(
			function (entries) {
				entries.forEach(function (entry) {
					if (entry.isIntersecting) {
						entry.target.classList.add('is-in');
						observer.unobserve(entry.target);
					}
				});
			},
			{ threshold: 0.12, rootMargin: '0px 0px -6% 0px' }
		);
		for (var j = 0; j < items.length; j++) {
			observer.observe(items[j]);
		}
	}

	if (document.readyState === 'loading') {
		document.addEventListener('DOMContentLoaded', function () {
			headerScroll();
			reveal();
		});
	} else {
		headerScroll();
		reveal();
	}
})();
