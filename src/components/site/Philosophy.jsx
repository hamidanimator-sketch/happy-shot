import { Link } from "react-router-dom";
import { Check } from "../icons.jsx";

const POINTS = [
  "Fermentation-based, never a syrup mix",
  "Natural carbonation created during fermentation",
  "No added sugar",
  "Real fruit and botanical ingredients",
  "Alcohol-free by design",
];

export default function Philosophy() {
  return (
    <section className="section section--cream" id="philosophy">
      <div className="container">
        <div className="story">
          <div className="philosophy__media" style={{ position: "relative", borderRadius: "26px", overflow: "hidden", aspectRatio: "4 / 5", background: "#e9efdd" }}>
            <img
              src="/media/apple.webp"
              alt="Happy Shot bottle with orchard apples"
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
              loading="lazy"
            />
          </div>
          <div>
            <span className="eyebrow">Our philosophy</span>
            <h2 className="display h2" style={{ margin: "0.7rem 0 1.1rem" }}>
              Natural ingredients.
              <br />A different refreshment.
            </h2>
            <p className="lede" style={{ maxWidth: "34rem" }}>
              Happy Shot is a fermented carbonated beverage built on fruit and botanicals. We let time do
              the work: a slow natural fermentation creates the sparkle, the depth and the character — no
              shortcuts, no added sugar.
            </p>
            <ul style={{ marginTop: "1.6rem", display: "grid", gap: "0.85rem" }}>
              <li className="philosophy__item">Fermentation-based beverage</li>
              <li className="philosophy__item">Carbonation created naturally through fermentation</li>
              <li className="philosophy__item">No added sugar</li>
              <li className="philosophy__item">Fruit and botanical ingredients</li>
              <li className="philosophy__item">Alcohol-free</li>
            </ul>
            <Link to="/story" className="btn" style={{ marginTop: "1.9rem" }}>
              Read our story
            </Link>
          </div>
        </div>
      </div>
    </section>
  );
}
