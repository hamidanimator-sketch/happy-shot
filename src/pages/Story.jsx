import { Link } from "react-router-dom";
import usePageMeta from "../lib/usePageMeta.js";
import { ArrowRight } from "../components/icons.jsx";

const CHAPTERS = [
  {
    step: "01",
    title: "Ingredients",
    copy: "Fruit, herbs and botanicals are selected at their peak, then cleaned, sliced and steeped cold to keep their character intact.",
  },
  {
    step: "02",
    title: "Fermentation",
    copy: "A slow, controlled fermentation builds the sparkle naturally. Nothing is force-carbonated, and no sugar is added along the way.",
  },
  {
    step: "03",
    title: "Bottling",
    copy: "Each batch is bottled in 250ml glass to hold the pressure and the aroma, then rested before it ever reaches a shelf.",
  },
];

export default function StoryPage() {
  usePageMeta(
    "Our Story — Happy Shot",
    "How Happy Shot turns fruit and botanicals into a naturally fermented, alcohol-free sparkling drink."
  );

  return (
    <>
      <section className="page-hero">
        <div className="container">
          <span className="eyebrow">Our story</span>
          <h1 className="display h1" style={{ margin: "0.7rem 0 0.9rem", maxWidth: "46rem" }}>
            Fermentation is patient.
            <br />
            <em style={{ fontStyle: "italic", color: "#2f5136" }}>So are we.</em>
          </h1>
          <p className="lede page-hero__copy">
            Happy Shot began with a question worth slowing down for: what if refreshment could taste of
            something real, without the sugar that usually comes with it?
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: 0 }}>
        <div className="container">
          <div className="story">
            <div className="story__media" style={{ aspectRatio: "4 / 5" }}>
              <img src="/media/grape.webp" alt="Happy Shot bottle with dark grapes" loading="lazy" />
            </div>
            <div>
              <span className="eyebrow">Our story</span>
              <h2 className="display h2" style={{ margin: "0.7rem 0 1rem" }}>
                From a kitchen table to a category of its own.
              </h2>
              <p className="lede">
                Happy Shot began with a simple question: why does refreshment have to be sweet? We started
                fermenting fruit at home — first for friends, then for a growing circle of people who
                wanted something drier, cleaner and more interesting than what the shelf offered.
              </p>
              <p className="lede" style={{ marginTop: "1rem" }}>
                The recipes grew from there. Apple, grape, barberry, date, lemon and ginger, mint, rosemary,
                tarragon, coffee — each one fermented on its own terms, in small batches, with time as the
                only accelerant.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section className="section section--forest">
        <div className="container">
          <span className="eyebrow" style={{ color: "var(--gold)" }}>The process</span>
          <h2 className="display h2" style={{ color: "var(--ivory)", margin: "0.7rem 0 2.4rem", maxWidth: "24ch" }}>
            Slow, careful, and entirely natural.
          </h2>
          <div className="grid-3">
            {CHAPTERS.map((chapter) => (
              <div key={chapter.step} style={{ borderTop: "1px solid rgba(252,249,242,0.18)", paddingTop: "1.2rem" }}>
                <p className="mono" style={{ color: "var(--gold)", fontSize: "0.7rem", letterSpacing: "0.2em" }}>
                  {chapter.step}
                </p>
                <h3 className="h3" style={{ color: "var(--ivory)", margin: "0.7rem 0 0.5rem" }}>
                  {chapter.title}
                </h3>
                <p style={{ fontSize: "0.9rem", lineHeight: 1.65, color: "rgba(252,249,242,0.66)" }}>
                  {chapter.copy}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="section section--ivory" style={{ textAlign: "center" }}>
        <div className="container">
          <h2 className="display h2" style={{ margin: "0 auto 1rem", maxWidth: "36rem" }}>
            Taste what patience does to fruit.
          </h2>
          <Link to="/products" className="btn">
            Discover our products <ArrowRight size={14} />
          </Link>
        </div>
      </section>
    </>
  );
}
