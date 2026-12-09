import InquiryForm from "../components/InquiryForm.jsx";
import { SITE } from "../data/site.js";
import usePageMeta from "../lib/usePageMeta.js";
import { Mail, MapPin, Phone } from "../components/icons.jsx";

const CARDS = [
  { icon: Mail, label: "Email", value: SITE.email, href: "mailto:" + SITE.email },
  { icon: Phone, label: "Phone", value: SITE.phone, href: "tel:" + SITE.phone.replace(/\s/g, "") },
  { icon: MapPin, label: "Studio", value: SITE.address },
];

export default function ContactPage() {
  usePageMeta(
    "Contact — Happy Shot",
    "Get in touch with the Happy Shot team about products, distribution or partnerships."
  );

  return (
    <>
      <section className="page-hero">
        <div className="container">
          <span className="eyebrow">Contact</span>
          <h1 className="display h1" style={{ margin: "0.7rem 0 0.9rem" }}>
            Let's talk.
          </h1>
          <p className="lede page-hero__copy">
            Product questions, distribution, press or partnerships — the team is one message away.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: "clamp(1.5rem, 3vw, 2.5rem)" }}>
        <div className="container distribution">
          <div style={{ display: "grid", gap: "1.6rem" }}>
            {CARDS.map((card) => {
              const IconComponent = card.icon;
              return (
                <div key={card.label} style={{ display: "flex", gap: "0.9rem", alignItems: "flex-start" }}>
                  <span className="feature__icon" style={{ width: 38, height: 38, marginBottom: 0, flex: "none" }}>
                    <IconComponent size={16} />
                  </span>
                  <div>
                    <p className="eyebrow">{card.label}</p>
                    {card.href ? (
                      <a href={card.href} style={{ color: "var(--forest)", fontSize: "0.95rem" }}>{card.value}</a>
                    ) : (
                      <p style={{ margin: "0.3rem 0 0", color: "var(--muted)", fontSize: "0.95rem" }}>{card.value}</p>
                    )}
                  </div>
                </div>
              );
            })}

            <div className="distribution__panel distribution__panel--light" style={{ marginTop: "0.6rem" }}>
              <h2 className="h3" style={{ marginBottom: "0.6rem" }}>Business inquiries</h2>
              <p className="lede" style={{ fontSize: "0.9rem" }}>
                Looking to stock or distribute Happy Shot? Use the{" "}
                <a href="/partners" style={{ color: "var(--forest)", textDecoration: "underline" }}>
                  distribution inquiry form
                </a>
                .
              </p>
            </div>
          </div>

          <div className="distribution__panel distribution__panel--light">
            <h2 className="h3" style={{ marginBottom: "0.6rem" }}>Send us a message</h2>
            <p className="lede" style={{ fontSize: "0.9rem", marginBottom: "1.4rem" }}>
              For product questions, press or anything else — we read every note.
            </p>
            <InquiryForm kind="contact" />
          </div>
        </div>
      </section>
    </>
  );
}
