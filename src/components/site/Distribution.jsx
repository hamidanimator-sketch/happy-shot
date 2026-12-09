import { Link } from "react-router-dom";
import InquiryForm from "../InquiryForm.jsx";
import { Check } from "../icons.jsx";

const POINTS = [
  "A premium, health-oriented concept in a category already established.",
  "Nine flavors across fruit, botanical and roasted profiles.",
  "A 250ml glass format built for retail, hospitality and on-the-go.",
  "Launch support and brand materials for every partner market.",
];

export default function Distribution() {
  return (
    <section className="section section--forest" id="distribution">
      <div className="container distribution">
        <div>
          <span className="eyebrow" style={{ color: "var(--gold)" }}>
            Business &amp; distribution
          </span>
          <h2 className="display h2" style={{ color: "var(--ivory)", margin: "0.7rem 0 1rem" }}>
            A new opportunity in the beverage market.
          </h2>
          <p className="lede" style={{ color: "rgba(252,249,242,0.68)", maxWidth: "34rem" }}>
            Discover a distinctive beverage concept designed for modern consumers and business partners
            seeking innovative, health-oriented beverage products.
          </p>

          <ul className="distribution__points">
            {POINTS.map((point) => (
              <li key={point} className="distribution__point">
                <Check size={15} />
                <span>{point}</span>
              </li>
            ))}
          </ul>

          <Link to="/partners" className="btn btn--light">
            Become our distribution partner
          </Link>
        </div>

        <div className="distribution__panel">
          <h3 className="h3" style={{ color: "var(--ivory)", marginBottom: "1.2rem" }}>
            Talk to our team
          </h3>
          <InquiryForm kind="distributor" dark />
        </div>
      </div>
    </section>
  );
}
