import { Link } from "react-router-dom";
import Logo from "./Logo.jsx";
import { NAV, SITE } from "../data/site.js";
import { Instagram, Linkedin, Mail, MapPin, Phone } from "./icons.jsx";

export default function Footer() {
  return (
    <footer className="footer">
      <div className="container">
        <div className="footer__top">
          <div>
            <Link to="/" aria-label="Happy Shot home">
              <Logo light />
            </Link>
            <p style={{ fontSize: "0.88rem", lineHeight: 1.7, marginTop: "1.1rem", maxWidth: "22rem" }}>
              Naturally fermented sparkling botanicals, bottled in small batches. Fruit, herbs and
              patience — nothing else added.
            </p>
            <div className="socials" style={{ marginTop: "1.4rem" }}>
              <a href={SITE.instagram} aria-label="Instagram" rel="noreferrer">
                <Instagram />
              </a>
              <a href={SITE.linkedin} aria-label="LinkedIn">
                <Linkedin />
              </a>
              <a href={`mailto:${SITE.email}`} aria-label="Email us">
                <Mail size={16} />
              </a>
            </div>
          </div>

          <div>
            <p className="footer__title">Navigate</p>
            <ul className="footer__list">
              {NAV.map((item) => (
                <li key={item.to}>
                  <Link to={item.to}>{item.label}</Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <p className="footer__title">Products</p>
            <ul className="footer__list">
              <li><Link to="/products">All flavors</Link></li>
              <li><Link to="/products/apple">Orchard Apple</Link></li>
              <li><Link to="/products/lemon-ginger">Lemon &amp; Ginger</Link></li>
              <li><Link to="/products/coffee">Roasted Coffee</Link></li>
            </ul>
          </div>

          <div>
            <p className="footer__title">Business</p>
            <ul className="footer__list">
              <li style={{ display: "flex", gap: "0.55rem", alignItems: "flex-start" }}>
                <Mail size={16} /> <a href={`mailto:${SITE.email}`}>{SITE.email}</a>
              </li>
              <li style={{ display: "flex", gap: "0.55rem", alignItems: "flex-start" }}>
                <Phone size={16} /> <a href={`tel:${SITE.phone.replace(/\s/g, "")}`}>{SITE.phone}</a>
              </li>
              <li style={{ display: "flex", gap: "0.55rem", alignItems: "flex-start" }}>
                <MapPin size={16} /> <span>{SITE.address}</span>
              </li>
            </ul>
            <Link to="/partners" className="btn btn--ghost-light btn--sm" style={{ marginTop: "1.25rem" }}>
              Distribution partnership
            </Link>
          </div>
        </div>

        <div className="footer__bottom">
          <span>© {new Date().getFullYear()} Happy Shot. All rights reserved.</span>
          <nav aria-label="Footer" style={{ display: "flex", gap: "1.25rem" }}>
            {NAV.slice(0, 4).map((item) => (
              <Link key={item.to} to={item.to}>{item.label}</Link>
            ))}
          </nav>
          <div className="socials">
            <a href="https://instagram.com" aria-label="Instagram" target="_blank" rel="noreferrer">
              <Instagram />
            </a>
            <a href="https://linkedin.com" aria-label="LinkedIn" target="_blank" rel="noreferrer">
              <Linkedin />
            </a>
            <a href={`mailto:${SITE.email}`} aria-label="Email us">
              <Mail size={16} />
            </a>
          </div>
        </div>
      </div>
    </footer>
  );
}
