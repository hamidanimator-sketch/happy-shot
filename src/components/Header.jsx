import { useEffect, useState } from "react";
import { Link, NavLink, useLocation } from "react-router-dom";
import { Menu, X, ArrowRight } from "./icons.jsx";
import Logo from "./Logo.jsx";
import { NAV } from "../data/site.js";

export default function Header() {
  const [scrolled, setScrolled] = useState(false);
  const [open, setOpen] = useState(false);
  const { pathname } = useLocation();

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 8);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  useEffect(() => setOpen(false), [pathname]);

  useEffect(() => {
    document.body.style.overflow = open ? "hidden" : "";
    return () => {
      document.body.style.overflow = "";
    };
  }, [open]);

  return (
    <>
      <header className={`header ${scrolled ? "header--scrolled" : ""}`}>
        <div className="container header__inner">
          <Link to="/" aria-label="Happy Shot home">
            <Logo />
          </Link>

          <nav className="nav header__nav" aria-label="Main">
            {NAV.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.to === "/"}
                className={({ isActive }) => `navlink ${isActive ? "is-active" : ""}`}
              >
                {item.label}
              </NavLink>
            ))}
          </nav>

          <div className="header__cta">
            <Link to="/partners" className="btn btn--sm">
              Become a Distributor <ArrowRight size={14} />
            </Link>
          </div>

          <button
            type="button"
            className="header__burger"
            aria-label={open ? "Close menu" : "Open menu"}
            aria-expanded={open}
            onClick={() => setOpen((value) => !value)}
          >
            {open ? <X size={18} /> : <Menu size={18} />}
          </button>
        </div>
      </header>

      <div className={`drawer ${open ? "is-open" : ""}`} aria-hidden={!open}>
        <div className="drawer__top">
          <Logo />
          <button type="button" className="drawer__close" aria-label="Close menu" onClick={() => setOpen(false)}>
            <X size={18} />
          </button>
        </div>
        <nav className="drawer__links" aria-label="Mobile">
          {NAV.map((item) => (
            <NavLink key={item.to} to={item.to} className="drawer__link" end={item.to === "/"}>
              {item.label}
            <ArrowRight size={18} />
            </NavLink>
          ))}
        </nav>
        <div className="drawer__cta">
          <Link to="/partners" className="btn btn--block">
            Become a Distributor
          </Link>
          <Link to="/products" className="btn btn--ghost btn--block">
            Discover Our Products
          </Link>
        </div>
      </div>
    </>
  );
}
