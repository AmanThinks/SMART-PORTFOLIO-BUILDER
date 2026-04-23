import { motion } from "framer-motion";

const reveal = {
  hidden: { opacity: 0, y: 50 },
  visible: {
    opacity: 1,
    y: 0,
    transition: { duration: 0.65, ease: "easeOut" },
  },
};

function Projects({ data }) {
  const featureList = (data.project_features || "")
    .split(",")
    .map((feature) => feature.trim())
    .filter(Boolean);

  return (
    <motion.section
      id="projects"
      className="px-6 py-20 text-white sm:px-10"
      variants={reveal}
      initial="hidden"
      whileInView="visible"
      viewport={{ once: true, amount: 0.25 }}
    >
      <div className="mx-auto max-w-6xl">
        <div className="max-w-2xl">
          <p className="text-sm font-semibold uppercase tracking-[0.35em] text-cyan-300">
            Projects
          </p>
          <h2 className="mt-4 text-3xl font-semibold sm:text-4xl">
            Work presented like a product showcase, not a resume line.
          </h2>
          <p className="mt-4 text-base leading-8 text-slate-400 sm:text-lg">
            A focused project section helps visitors quickly understand what was
            built, why it matters, and which technologies were used.
          </p>
        </div>

        <div className="mt-10 grid gap-8 lg:grid-cols-[1.15fr_0.85fr]">
          <motion.article
            variants={reveal}
            className="rounded-[2rem] border border-white/10 bg-white/[0.06] p-8 shadow-[0_25px_80px_rgba(4,10,28,0.35)] backdrop-blur"
          >
            <div className="rounded-[1.5rem] border border-white/10 bg-[linear-gradient(160deg,rgba(34,211,238,0.15),rgba(37,99,235,0.08))] p-5">
              <div className="mb-5 flex gap-2">
                <span className="h-3 w-3 rounded-full bg-white/70" />
                <span className="h-3 w-3 rounded-full bg-white/50" />
                <span className="h-3 w-3 rounded-full bg-white/30" />
              </div>
              <div className="rounded-[1.25rem] border border-white/10 bg-slate-950/60 p-5">
                <p className="text-sm uppercase tracking-[0.3em] text-slate-400">
                  Project Card
                </p>
                <h3 className="mt-4 text-3xl font-semibold text-white">
                  {data.project_name || "Project title"}
                </h3>
                <p className="mt-4 text-slate-300">
                  {data.project_problem || "Describe the challenge your project solves."}
                </p>
                <div className="mt-5 flex flex-wrap gap-2">
                  {(data.project_tech || "")
                    .split(",")
                    .map((item) => item.trim())
                    .filter(Boolean)
                    .slice(0, 4)
                    .map((item) => (
                      <span
                        key={item}
                        className="rounded-full border border-cyan-300/20 bg-cyan-400/10 px-3 py-1 text-xs text-cyan-100"
                      >
                        {item}
                      </span>
                    ))}
                </div>
              </div>
            </div>
          </motion.article>

          <motion.div variants={reveal} className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-8 shadow-[0_25px_80px_rgba(4,10,28,0.35)]">
            <p className="text-sm uppercase tracking-[0.3em] text-slate-400">
              Key Features
            </p>
            <div className="mt-6 space-y-3">
              {featureList.length > 0 ? (
                featureList.map((feature) => (
                  <div
                    key={feature}
                    className="rounded-2xl border border-white/8 bg-white/5 px-4 py-4 text-slate-200 transition duration-300 hover:-translate-y-1 hover:border-cyan-300/30 hover:bg-cyan-400/10"
                  >
                    {feature}
                  </div>
                ))
              ) : (
                <p className="text-slate-400">Project features will appear here.</p>
              )}
            </div>
          </motion.div>
        </div>
      </div>
    </motion.section>
  );
}

export default Projects;
