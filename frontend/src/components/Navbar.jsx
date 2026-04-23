const navItems = [
  { label: "Home", href: "#home" },
  { label: "About", href: "#about" },
  { label: "Projects", href: "#projects" },
  { label: "Contact", href: "#contact" },
];

function Navbar({ theme = "dark", onToggleTheme }) {
  return (
    <header
      className={
        theme === "light"
          ? "sticky top-0 z-50 border-b border-slate-200 bg-white/80 backdrop-blur-xl"
          : "sticky top-0 z-50 border-b border-white/10 bg-[#050816]/80 backdrop-blur-xl"
      }
    >
      <nav className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4 sm:px-10">
        <a
          href="#home"
          className={
            theme === "light"
              ? "text-lg font-semibold uppercase tracking-[0.3em] text-slate-900"
              : "text-lg font-semibold uppercase tracking-[0.3em] text-white"
          }
        >
          DevCraft
        </a>

        <div className="flex flex-wrap items-center gap-2 sm:gap-3">
          {navItems.map((item) => (
            <a
              key={item.label}
              href={item.href}
              className={
                theme === "light"
                  ? "rounded-full border border-slate-200 px-4 py-2 text-sm text-slate-600 transition duration-300 hover:-translate-y-0.5 hover:border-cyan-400/40 hover:bg-cyan-500/10 hover:text-slate-900"
                  : "rounded-full border border-white/10 px-4 py-2 text-sm text-slate-300 transition duration-300 hover:-translate-y-0.5 hover:border-cyan-300/40 hover:bg-cyan-400/10 hover:text-white"
              }
            >
              {item.label}
            </a>
          ))}
          <button
            type="button"
            onClick={onToggleTheme}
            className={
              theme === "light"
                ? "rounded-full border border-slate-200 px-4 py-2 text-sm text-slate-700 transition duration-300 hover:-translate-y-0.5 hover:border-cyan-400/40 hover:bg-cyan-500/10"
                : "rounded-full border border-white/10 px-4 py-2 text-sm text-slate-300 transition duration-300 hover:-translate-y-0.5 hover:border-cyan-300/40 hover:bg-cyan-400/10"
            }
          >
            {theme === "light" ? "Dark Mode" : "Light Mode"}
          </button>
        </div>
      </nav>
    </header>
  );
}

export default Navbar;
