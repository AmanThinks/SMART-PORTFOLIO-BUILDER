import { useEffect, useState } from "react";
import Navbar from "../components/Navbar";
import Hero from "../components/Hero";
import About from "../components/About";
import Projects from "../components/Projects";
import Contact from "../components/Contact";
import Footer from "../components/Footer";

function DevCraftTemplate({ data }) {
  const [theme, setTheme] = useState("dark");

  useEffect(() => {
    const savedTheme = window.localStorage.getItem("devcraft-theme");
    if (savedTheme === "light" || savedTheme === "dark") {
      setTheme(savedTheme);
    }
  }, []);

  useEffect(() => {
    window.localStorage.setItem("devcraft-theme", theme);
  }, [theme]);

  return (
    <div
      className={
        theme === "light"
          ? "min-h-screen bg-slate-100 text-slate-900 transition-colors duration-300"
          : "min-h-screen bg-[#050816] text-gray-100 transition-colors duration-300"
      }
    >
      <Navbar theme={theme} onToggleTheme={() => setTheme(theme === "light" ? "dark" : "light")} />
      <main>
        <Hero data={data} theme={theme} />
        <About data={data} />
        <Projects data={data} />
        <Contact data={data} />
      </main>
      <Footer data={data} />
    </div>
  );
}

export default DevCraftTemplate;
