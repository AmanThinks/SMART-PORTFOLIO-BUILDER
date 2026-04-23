function Footer({ data }) {
  return (
    <footer className="border-t border-white/10 bg-[#030712] px-6 py-8 text-slate-400 sm:px-10">
      <div className="mx-auto flex max-w-6xl flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <p className="text-lg font-semibold text-white">{data.full_name || "Your Name"}</p>
          <p className="text-sm text-slate-400">
            {data.target_role || "Portfolio Website"}
          </p>
        </div>
        <div className="text-sm">
          <p>{data.email || "your@email.com"}</p>
          <p className="mt-1">Designed to feel like a modern personal website.</p>
        </div>
      </div>
    </footer>
  );
}

export default Footer;
