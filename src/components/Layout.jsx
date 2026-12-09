import { Outlet } from "react-router-dom";
import Header from "./Header.jsx";
import Footer from "./Footer.jsx";
import Bubbles from "./Bubbles.jsx";

export default function Layout() {
  return (
    <>
      <Bubbles />
      <Header />
      <main id="main">
        <Outlet />
      </main>
      <Footer />
    </>
  );
}
