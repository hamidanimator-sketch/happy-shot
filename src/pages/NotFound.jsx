import { Link } from "react-router-dom";
import usePageMeta from "../lib/usePageMeta.js";
import { ArrowRight } from "../components/icons.jsx";

export default function NotFound() {
  usePageMeta("Page not found — Happy Shot", "The page you are looking for could not be found.");

  return (
    <section className="section" style={{ paddingBlock: "clamp(4rem, 10vw, 8rem)", textAlign: "center" }}>
      <div className="container">
        <span className="eyebrow">404</span>
        <h1 className="display h1" style={{ margin: "0.8rem 0 1rem" }}>
          This pour is empty.
        </h1>
        <p className="lede" style={{ margin: "0 auto 2rem", maxWidth: "28rem" }}>
          The page you're looking for isn't here. Let's get you back to something refreshing.
        </p>
        <Link to="/" className="btn">
          Back to home <ArrowRight size={14} />
        </Link>
      </div>
    </section>
  );
}
