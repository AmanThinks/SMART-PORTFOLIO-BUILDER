import { motion } from "framer-motion";

function Hero({ data, theme = "dark" }) {
  const initials = (data.full_name || "Portfolio")
    .split(" ")
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part[0]?.toUpperCase() || "")
    .join("");

  return (
    <section
      id="home"
      className={
        theme === "light"
          ? "relative overflow-hidden px-6 pb-16 pt-24 text-slate-900 sm:px-10 sm:pt-28"
          : "relative overflow-hidden px-6 pb-16 pt-24 text-white sm:px-10 sm:pt-28"
      }
    >
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_top_left,_rgba(34,211,238,0.18),_transparent_34%),radial-gradient(circle_at_bottom_right,_rgba(59,130,246,0.2),_transparent_28%)]" />
      <div className="relative mx-auto grid max-w-6xl items-center gap-10 lg:grid-cols-[1.15fr_0.85fr]">
        <div>
          <motion.p
            initial={{ opacity: 0, y: -18 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="text-sm font-semibold uppercase tracking-[0.4em] text-cyan-300"
          >
            Home
          </motion.p>

          <motion.div
            initial={{ opacity: 0, scale: 0.92, y: 20 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="mb-6 flex items-center gap-5"
          >
            <div className="flex h-24 w-24 shrink-0 items-center justify-center rounded-full bg-gradient-to-br from-cyan-300 to-blue-600 text-3xl font-bold text-white shadow-[0_18px_40px_rgba(37,99,235,0.35)] sm:h-28 sm:w-28">
              {initials || "PF"}
            </div>
            <div className={theme === "light" ? "text-slate-500" : "text-slate-400"}>
              <p className="text-sm font-medium uppercase tracking-[0.25em]">
                Profile Area
              </p>
              <p className="mt-2 max-w-xs text-sm leading-6">
                A dedicated photo/avatar space makes the portfolio feel more personal.
              </p>
            </div>
          </motion.div>

          <motion.h1
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7 }}
            className="mt-5 max-w-3xl text-5xl font-semibold leading-tight sm:text-6xl"
          >
            {data.full_name}
          </motion.h1>

          <motion.p
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.1 }}
            className="mt-5 text-xl text-cyan-200 sm:text-2xl"
          >
            {data.target_role}
          </motion.p>

          <motion.p
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.9, delay: 0.2 }}
            className={
              theme === "light"
                ? "mt-6 max-w-2xl text-base leading-8 text-slate-600 sm:text-lg"
                : "mt-6 max-w-2xl text-base leading-8 text-slate-300 sm:text-lg"
            }
          >
            {data.project_problem ||
              "I create responsive and thoughtful digital experiences that present work, skills, and story like a real portfolio website."}
          </motion.p>

          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 1, delay: 0.3 }}
            className="mt-10 flex flex-wrap gap-4"
          >
            <a
              href="#projects"
              className="rounded-full bg-cyan-400 px-6 py-3 font-medium text-slate-950 transition duration-300 hover:-translate-y-1 hover:bg-cyan-300 hover:shadow-[0_14px_35px_rgba(34,211,238,0.3)]"
            >
              View Projects
            </a>
            <a
              href="#contact"
              className="rounded-full border border-white/15 px-6 py-3 font-medium text-white transition duration-300 hover:-translate-y-1 hover:border-cyan-300/50 hover:bg-white/5"
            >
              Contact Me
            </a>
          </motion.div>
        </div>

        <motion.div
          initial={{ opacity: 0, scale: 0.95, y: 30 }}
          animate={{ opacity: 1, scale: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.2 }}
          className={
            theme === "light"
              ? "rounded-[2rem] border border-slate-200 bg-white/80 p-8 shadow-[0_30px_80px_rgba(148,163,184,0.22)] backdrop-blur"
              : "rounded-[2rem] border border-white/10 bg-white/[0.06] p-8 shadow-[0_30px_80px_rgba(2,6,23,0.55)] backdrop-blur"
          }
        >
          <p className={theme === "light" ? "text-sm uppercase tracking-[0.3em] text-slate-500" : "text-sm uppercase tracking-[0.3em] text-slate-400"}>
            Quick Snapshot
          </p>
          <div className="mt-6 space-y-5">
            <div>
              <p className={theme === "light" ? "text-sm text-slate-500" : "text-sm text-slate-400"}>Experience</p>
              <p className={theme === "light" ? "mt-1 text-lg font-semibold text-slate-900" : "mt-1 text-lg font-semibold text-white"}>
                {data.experience_level || "Growing developer"}
              </p>
            </div>
            <div>
              <p className={theme === "light" ? "text-sm text-slate-500" : "text-sm text-slate-400"}>Core Stack</p>
              <p className={theme === "light" ? "mt-1 text-lg font-semibold text-slate-900" : "mt-1 text-lg font-semibold text-white"}>
                {data.project_tech || data.skills || "React, APIs, modern web tools"}
              </p>
            </div>
            <div>
              <p className={theme === "light" ? "text-sm text-slate-500" : "text-sm text-slate-400"}>Location</p>
              <p className={theme === "light" ? "mt-1 text-lg font-semibold text-slate-900" : "mt-1 text-lg font-semibold text-white"}>
                {data.location || "Available remotely"}
              </p>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}

export default Hero;
