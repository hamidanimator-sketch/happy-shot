import { Link } from "react-router-dom";
import { ArrowRight } from "../icons.jsx";

export default function BrandStory() {
  return (
    <section className="section section--forest">
      <div className="container story">
        <div className="story__media">
          <img
            src="/media/coffee.webp"
            alt="Happy Shot bottle with roasted coffee, in warm light"
            loading="lazy"
          />
        </div>
        <div>
          <span className="eyebrow" style={{ color: "var(--gold)" }}>
            Our story
          </span>
          <h2 className="display h2" style={{ color: "var(--ivory)", margin: "0.7rem 0 1rem" }}>
            Fermentation is patient. So are we.
          </h2>
          <p className="story__quote">
            “We wanted a drink that tastes like something — not like sweetened water with a picture of
            fruit on the label.”
          </p>
          <p className="lede" style={{ color: "rgba(252,249,242,0.72)" }}>
            Happy Shot began with a simple observation: the best refreshment is rarely the loudest. We
            looked to fermentation — one of the oldest ways of preserving and transforming fruit — and
            rebuilt the everyday sparkling drink around it.
          </p>
          <p className="lede" style={{ color: "rgba(252,249,242,0.62)", marginTop: "1rem" }}>
            Fruit and botanicals are steeped, fermented and bottled in small batches. The carbonation is
            natural, the sugar is not added, and the character comes from time rather than additives.
          </p>
          <Link to="/story" className="btn btn--light" style={{ marginTop: "1.9rem" }}>
            Our story
          </Link>
        </div>
      </div>
    </section>
  );
}
