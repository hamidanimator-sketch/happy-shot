import { Link } from "react-router-dom";
import ProductCard from "../ProductCard.jsx";
import { ArrowRight } from "../icons.jsx";
import { PRODUCTS } from "../../data/products.js";

export default function FlavorCollection({ limit, showViewAll = true }) {
  const products = limit ? PRODUCTS.slice(0, limit) : PRODUCTS;

  return (
    <section className="section section--ivory" id="flavors">
      <div className="container">
        <div className="section__head">
          <div>
            <span className="eyebrow">The Collection</span>
            <h2 className="display h2" style={{ margin: "0.6rem 0 0.5rem" }}>
              Shop by flavor
            </h2>
            <p className="lede">Nine fermented recipes in one 250ml bottle. Find your daily pour.</p>
          </div>
          {showViewAll && (
            <Link to="/products" className="link-arrow" style={{ whiteSpace: "nowrap" }}>
              View all flavors <ArrowRight size={14} />
            </Link>
          )}
        </div>

        <div className="flavor-grid">
          {products.map((product) => (
            <ProductCard
              key={product.slug}
              product={product}
              variant={product.image === "/media/hero-bottle.webp" ? "contain" : "cover"}
            />
          ))}
        </div>
      </div>
    </section>
  );
}
