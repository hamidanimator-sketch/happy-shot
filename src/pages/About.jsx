import usePageMeta from "../lib/usePageMeta.js";
import WhyHappyShot from "../components/site/WhyHappyShot.jsx";
import Stats from "../components/site/Stats.jsx";
import Philosophy from "../components/site/Philosophy.jsx";
import FinalCta from "../components/site/FinalCta.jsx";

const VALUES = [
  {
    title: "Honest ingredients",
    copy: "Fruit, herbs, botanicals. If it is not needed for flavor, it does not go in the bottle.",
  },
  {
    title: "Natural process",
    copy: "Fermentation, not additives, creates the sparkle and the depth in every batch.",
  },
  {
    title: "Considered design",
    copy: "A 250ml glass bottle, a quiet label and a pour that belongs on a good table.",
  },
];

export default function AboutPage() {
  usePageMeta(
    "About us — Happy Shot",
    "Happy Shot is a fermented sparkling beverage brand built on fruit, botanicals and time."
  );

  return (
    <>
      <section className="page-hero">
        <div className="container">
          <span className="eyebrow">About us</span>
          <h1 className="display h1" style={{ margin: "0.7rem 0 0.9rem", maxWidth: "46rem" }}>
            A different refreshment, made the long way round.
          </h1>
          <p className="lede page-hero__copy">
            We are a beverage team obsessed with what fermentation can do to fruit. Happy Shot exists to
            prove that a drink can be refreshing, complex and completely free of added sugar at the same
            time.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: "clamp(1.5rem, 3vw, 2.5rem)" }}>
        <div className="container">
          <div className="grid-3">
            {VALUES.map((value) => (
              <div key={value.title} className="feature">
                <h3 className="feature__h">{value.title}</h3>
                <p className="feature__p">{value.copy}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <Philosophy />
      <WhyHappyShot />
      <Stats />
      <FinalCta />
    </>
  );
}
