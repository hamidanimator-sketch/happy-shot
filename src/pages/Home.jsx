import Hero from "../components/site/Hero.jsx";
import FlavorCollection from "../components/site/FlavorCollection.jsx";
import Philosophy from "../components/site/Philosophy.jsx";
import WhyHappyShot from "../components/site/WhyHappyShot.jsx";
import BrandStory from "../components/site/BrandStory.jsx";
import Distribution from "../components/site/Distribution.jsx";
import Stats from "../components/site/Stats.jsx";
import FinalCta from "../components/site/FinalCta.jsx";
import Newsletter from "../components/site/Newsletter.jsx";
import usePageMeta from "../lib/usePageMeta.js";

export default function HomePage() {
  usePageMeta(
    "Happy Shot — Naturally Fermented Sparkling Botanicals",
    "Happy Shot is a naturally fermented sparkling drink made with real fruit and botanicals. Nine flavors, no added sugar, no alcohol."
  );

  return (
    <>
      <Hero />
      <FlavorCollection />
      <Philosophy />
      <WhyHappyShot />
      <BrandStory />
      <Distribution />
      <Stats />
      <FinalCta />
      <Newsletter />
    </>
  );
}
