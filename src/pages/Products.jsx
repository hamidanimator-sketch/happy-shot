import { useState } from "react";
import ProductCard from "../components/ProductCard.jsx";
import FinalCta from "../components/site/FinalCta.jsx";
import { PRODUCTS } from "../data/products.js";
import usePageMeta from "../lib/usePageMeta.js";

const CATEGORIES = ["All", ...Array.from(new Set(PRODUCTS.map((product) => product.category)))];

export default function ProductsPage() {
  usePageMeta(
    "Products — Happy Shot",
    "Explore the Happy Shot collection: fruit, botanical and roasted fermented sparkling drinks in 250ml glass bottles."
  );

  const [active, setCategory] = useState("All");
  const visible = active === "All" ? PRODUCTS : PRODUCTS.filter((product) => product.category === active);

  return (
    <>
      <section className="page-hero">
        <div className="container">
          <span className="eyebrow">The collection</span>
          <h1 className="display h1" style={{ margin: "0.7rem 0 0.9rem" }}>
            Nine flavors.
            <br />
            One <em style={{ fontStyle: "italic", color: "#2f5136" }}>daily pour.</em>
          </h1>
          <p className="lede page-hero__copy">
            Fruit, herbs and botanicals, slowly fermented into a 250ml bottle. No added sugar, no alcohol,
            no two flavors alike.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: "clamp(1.5rem, 3vw, 2.5rem)" }}>
        <div className="container">
          <div className="badge-row" style={{ marginBottom: "2rem" }}>
            {CATEGORIES.map((category) => (
              <button
                key={category}
                type="button"
                onClick={() => setCategory(category)}
                className="badge"
                style={
                  category === active
                    ? { background: "var(--forest)", color: "var(--ivory)", borderColor: "var(--forest)" }
                    : undefined
                }
              >
                {category}
              </button>
            ))}
          </div>

          <div className="flavor-grid">
            {visible.map((product) => (
              <ProductCard key={product.slug} product={product} variant={product.image === "/media/hero-bottle.webp" ? "contain" : "cover"} />
            ))}
          </div>
        </div>
      </section>

      <FinalCta />
    </>
  );
}
