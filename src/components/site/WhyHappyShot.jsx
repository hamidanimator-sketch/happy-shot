import { Leaf, ShieldCheck, Sparkles, Sprout } from "../icons.jsx";

const FEATURES = [
  {
    icon: Sprout,
    title: "Natural Fermentation",
    copy: "Every bottle is fermented slowly in small batches, letting time build the character and the sparkle.",
  },
  {
    icon: ShieldCheck,
    title: "No Added Sugar",
    copy: "Nothing sweetened in the bottle. Only what the fruit and botanicals bring on their own.",
  },
  {
    icon: Leaf,
    title: "Fruit & Botanicals",
    copy: "Real fruit, herbs and botanicals — chosen for flavor, not for shortcuts.",
  },
  {
    icon: Sparkles,
    title: "A Different Refreshment",
    copy: "Dry, layered and quietly complex. A drink made to be savoured rather than simply consumed.",
  },
];

export default function WhyHappyShot() {
  return (
    <section className="section section--sage">
      <div className="container">
        <div className="section__head">
          <div>
            <span className="eyebrow">Why Happy Shot</span>
            <h2 className="display h2" style={{ margin: "0.6rem 0 0.5rem" }}>
              A different kind of refreshment
            </h2>
            <p className="lede">Four principles shape every bottle we make.</p>
          </div>
        </div>

        <div className="feature-grid">
          {FEATURES.map((feature) => {
            const Icon = feature.icon;
            return (
              <article className="feature" key={feature.title}>
                <div className="feature__icon">
                  <Icon size={20} />
                </div>
                <h3 className="feature__h">{feature.title}</h3>
                <p className="feature__p">{feature.copy}</p>
              </article>
            );
          })}
        </div>
      </div>
    </section>
  );
}
