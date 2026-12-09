import { Link } from "react-router-dom";

export default function FinalCta() {
  return (
    <section className="cta">
      <div className="container cta__grid">
        <div>
          <span className="eyebrow" style={{ color: "var(--gold)" }}>Happy Shot</span>
          <h2 className="display h2" style={{ color: "var(--ivory)", margin: "0.7rem 0 1rem" }}>
            Refreshing moments.
            <br />
            <em style={{ fontStyle: "italic", color: "var(--sage)" }}>Naturally different.</em>
          </h2>
          <p className="lede" style={{ color: "rgba(252,249,242,0.68)", maxWidth: "30rem" }}>
            Grab your favorite flavor today and make every moment special.
          </p>
          <Link to="/products" className="btn btn--gold" style={{ marginTop: "1.8rem" }}>
            Discover Happy Shot
          </Link>
        </div>
        <div className="cta__media">
          <img
            className="cta__bottle"
            src="/media/lemon-ginger.webp"
            alt="Happy Shot bottle surrounded by fresh citrus"
            loading="lazy"
          />
        </div>
      </div>
    </section>
  );
}
