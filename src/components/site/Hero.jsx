import { Link } from "react-router-dom";
import { ArrowDown, ArrowRight, Leaf, ShieldCheck, Sparkles } from "../icons.jsx";

export default function Hero() {
  return (
    <section className="hero">
      <div className="container hero__grid">
        <div>
          <span className="eyebrow">Natural Fermentation</span>
          <h1 className="display h1 hero__title">
            Real Fruit.
            <br />
            Pure <em>Refreshment.</em>
          </h1>
          <p className="lede hero__copy">
            Happy Shot brings you naturally fermented sparkling drinks, crafted with real fruit and
            botanical ingredients for a cleaner, more considered kind of refreshment.
          </p>

          <div className="hero__actions">
            <Link to="/products" className="btn">
              Discover Our Products <ArrowRight size={15} />
            </Link>
            <Link to="/partners" className="btn btn--ghost">
              Become a Distributor
            </Link>
          </div>

          <div className="hero__trust">
            <div className="hero__trust-item">
              <Sparkles size={17} />
              <span>Naturally carbonated through fermentation</span>
            </div>
            <div className="hero__trust-item">
              <ShieldCheck size={17} />
              <span>No added sugar, no alcohol</span>
            </div>
            <div className="hero__trust-item">
              <Sparkles size={17} />
              <span>250ml glass bottle</span>
            </div>
          </div>

          <a href="#flavors" className="hero__scroll">
            <span>
              <ArrowDown size={13} />
            </span>
            Scroll to explore
          </a>
        </div>

        <div className="hero__stage">
          <div className="hero__halo" aria-hidden="true" />
          <img
            className="hero__bottle"
            src="/media/hero-bottle.webp"
            alt="Happy Shot 250ml glass bottle with fresh mint and lemon"
            width="860"
            height="1146"
          />
          <p className="hero__note" aria-hidden="true">
            Fresh vibes only
          </p>
        </div>
      </div>
    </section>
  );
}
