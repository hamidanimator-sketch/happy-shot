import InquiryForm from "../components/InquiryForm.jsx";
import { Check } from "../components/icons.jsx";
import usePageMeta from "../lib/usePageMeta.js";

const BENEFITS = [
  {
    title: "A category with room",
    copy: "A fermented sparkling drink that sits between soft drinks, kombucha and premium water.",
  },
  {
    title: "Retail-ready format",
    copy: "250ml glass bottles designed for shelf presence, hospitality service and on-the-go.",
  },
  {
    title: "Support that travels",
    copy: "Launch materials, product training and brand assets for every partner market.",
  },
];

export default function PartnersPage() {
  usePageMeta(
    "Distribution partnership — Happy Shot",
    "Partner with Happy Shot: a distinctive, health-oriented fermented beverage concept for distributors and retailers."
  );

  return (
    <div>
      <section className="page-hero">
        <div className="container">
          <span className="eyebrow">Business &amp; distribution</span>
          <h1 className="display h1" style={{ margin: "0.7rem 0 0.9rem", maxWidth: "52rem" }}>
            A new opportunity in the beverage market.
          </h1>
          <p className="lede page-hero__copy">
            Discover a distinctive beverage concept designed for modern consumers and business partners
            seeking innovative, health-oriented beverage products.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: "clamp(1.5rem, 3vw, 2.5rem)" }}>
        <div className="container distribution">
          <div>
            <div style={{ display: "grid", gap: "1.6rem" }}>
              {BENEFITS.map((benefit) => (
                <div key={benefit.title} className="distribution__point">
                  <span
                    className="feature__icon"
                    style={{ width: 34, height: 34, marginBottom: 0, flex: "none" }}
                  >
                    <Check size={15} />
                  </span>
                  <div>
                    <p className="h3" style={{ fontSize: "1.05rem" }}>
                      {benefit.title}
                    </p>
                    <p style={{ fontSize: "0.9rem", lineHeight: 1.6, color: "var(--muted)", margin: "0.35rem 0 0" }}>
                      {benefit.copy}
                    </p>
                  </div>
                </div>
              ))}
            </div>

            <div className="badge-row" style={{ marginTop: "2rem" }}>
              <span className="badge">Retail</span>
              <span className="badge">Hospitality</span>
              <span className="badge">Wholesale</span>
              <span className="badge">Export</span>
            </div>
          </div>

          <div className="distribution__panel distribution__panel--light">
            <h2 className="h3" style={{ marginBottom: "1.1rem" }}>
              Become our distribution partner
            </h2>
            <p className="lede" style={{ fontSize: "0.9rem", marginBottom: "1.4rem" }}>
              Tell us about your market and we'll come back with terms, samples and next steps.
            </p>
            <InquiryForm kind="distributor" />
          </div>
        </div>
      </section>
    </div>
  );
}
