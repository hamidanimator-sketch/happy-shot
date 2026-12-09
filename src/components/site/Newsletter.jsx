import { useState } from "react";
import { ArrowRight } from "../icons.jsx";

export default function Newsletter() {
  const [email, setEmail] = useState("");
  const [sent, setSent] = useState(false);

  return (
    <section style={{ paddingBlock: "clamp(2.5rem, 5vw, 4rem)" }}>
      <div className="container">
        <div className="newsletter">
          <div>
            <span className="eyebrow">Stay refreshed</span>
            <h2 className="display h2" style={{ margin: "0.6rem 0 0.5rem" }}>
              Stay Happy.
              <br />
              Stay Shot.
            </h2>
            <p className="lede" style={{ maxWidth: "24rem" }}>
              First to hear about new flavors, seasonal releases and where to find us.
            </p>
          </div>

          <div>
            {sent ? (
              <p className="form__status form__status--ok">Thank you — you're on the list.</p>
            ) : (
              <form
                className="newsletter__form"
                onSubmit={(event) => {
                  event.preventDefault();
                  if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(email.trim())) return;
                  setSent(true);
                  setEmail("");
                }}
              >
                <label htmlFor="newsletter-email" className="sr-only">
                  Email address
                </label>
                <input
                  id="newsletter"
                  type="email"
                  placeholder="Your email address"
                  value={email}
                  onChange={(event) => setEmail(event.target.value)}
                  aria-label="Email address"
                />
                <button type="submit" className="btn btn--sm">
                  Subscribe <ArrowRight size={13} />
                </button>
              </form>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
