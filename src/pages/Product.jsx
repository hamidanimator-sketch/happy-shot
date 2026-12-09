import { Link, useParams } from "react-router-dom";
import ProductCard from "../components/ProductCard.jsx";
import { PRODUCTS, getProduct } from "../data/products.js";
import usePageMeta from "../lib/usePageMeta.js";
import { ArrowLeft, ArrowRight } from "../components/icons.jsx";
import NotFound from "./NotFound.jsx";

export default function ProductPage() {
  const { slug } = useParams();
  const product = getProduct(slug);

  usePageMeta(
    product ? product.name + " — Happy Shot" : "Happy Shot",
    product ? product.description : "Explore the Happy Shot collection."
  );

  if (!product) return <NotFound />;

  const related = PRODUCTS.filter((item) => item.slug !== product.slug).slice(0, 4);
  const contain = product.image === "/media/hero-bottle.webp";

  return (
    <>
      <section className="section" style={{ paddingTop: "clamp(2rem, 3vw, 2.5rem)", paddingBottom: 0 }}>
        <div className="container">
          <Link to="/products" className="link-arrow" style={{ marginBottom: "1.5rem" }}>
            <ArrowLeft size={14} /> All flavors
          </Link>

          <div className="pdp">
            <div className={`pdp__media ${contain ? "pdp__media--contain" : ""}`} style={{ "--tint": product.tint }}>
              <img src={product.image} alt={product.name + " bottle"} />
            </div>

            <div>
              <span className="eyebrow">{product.category}</span>
              <h1 className="display" style={{ fontSize: "clamp(2.1rem, 4vw, 3.3rem)", lineHeight: 1.05, margin: "0.6rem 0 0.9rem" }}>
                {product.name}
              </h1>
              <p className="lede" style={{ maxWidth: "34rem" }}>{product.description}</p>

              <div className="pdp__notes">
                {product.notes.map((note) => (
                  <span className="pdp__note" key={note}>{note}</span>
                ))}
              </div>

              <div className="pdp__meta">
                <div>
                  <p className="eyebrow">Format</p>
                  <p style={{ margin: "0.35rem 0 0", fontSize: "0.92rem", color: "var(--muted)" }}>
                    250ml glass bottle · naturally carbonated · no added sugar · alcohol-free
                  </p>
                </div>
              </div>

              <div style={{ display: "flex", flexWrap: "wrap", gap: "0.7rem", marginTop: "2rem" }}>
                <Link to="/partners" className="btn">Become a distributor</Link>
                <Link to="/contact" className="btn btn--ghost">Ask about this flavor</Link>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="section section--cream" style={{ marginTop: "clamp(2.5rem, 5vw, 4rem)" }}>
        <div className="container">
          <div className="section__head">
            <div>
              <span className="eyebrow">More to discover</span>
              <h2 className="display h2" style={{ marginTop: "0.6rem" }}>Pairs well with</h2>
            </div>
            <Link to="/products" className="link-arrow">
              View all flavors <ArrowRight size={14} />
            </Link>
          </div>

          <div className="flavor-grid">
            {related.map((item) => (
              <ProductCard
                key={item.slug}
                product={item}
                variant={item.image === "/media/hero-bottle.webp" ? "contain" : "cover"}
              />
            ))}
          </div>
        </div>
      </section>
    </>
  );
}
