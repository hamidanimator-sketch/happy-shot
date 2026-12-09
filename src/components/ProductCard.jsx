import { Link } from "react-router-dom";
import { ArrowRight } from "./icons.jsx";

export default function ProductCard({ product, variant = "cover" }) {
  return (
    <Link
      to={`/products/${product.slug}`}
      className={`card ${variant === "contain" ? "card--contain" : ""}`}
      style={{ "--card-tint": product.tint }}
      aria-label={`${product.name} — discover more`}
    >
      <div className="card__media">
        <img
          className="card__img"
          src={product.image}
          alt={`${product.name} 250ml Happy Shot bottle`}
          loading="lazy"
          decoding="async"
        />
      </div>
      <div className="card__body">
        <span className="card__cat">{product.category}</span>
        <h3 className="card__name">{product.name}</h3>
        <p className="card__desc">{product.tagline}</p>
        <div className="card__foot">
          <span className="link-arrow">
            Discover more <ArrowRight size={14} />
          </span>
        </div>
      </div>
    </Link>
  );
}
