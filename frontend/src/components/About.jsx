import { motion } from "framer-motion";

const fadeInUp = {
  hidden: { opacity: 0, y: 50 },
  visible: {
    opacity: 1,
    y: 0,
    transition: { duration: 0.6, ease: "easeOut" },
  },
};

function About({ data }) {
  const skills = (data.skills || "")
    .split(",")
    .map((skill) => skill.trim())
    .filter(Boolean);

  const highlights = [
    data.experience_level && `${data.experience_level} experience level`,
    data.location && `Based in ${data.location}`,
    data.degree && `Studied ${data.degree}`,
  ].filter(Boolean);

  return (
    <motion.section
      id="about"
      className="relative px-6 py-20 text-white sm:px-10"
      variants={fadeInUp}
      initial="hidden"
      whileInView="visible"
      viewport={{ once: true, amount: 0.25 }}
    >
      <div className="mx-auto grid max-w-6xl gap-8 lg:grid-cols-[1.15fr_0.85fr]">
        <div className="rounded-[2rem] border border-white/10 bg-white/[0.06] p-8 shadow-[0_25px_80px_rgba(4,10,28,0.35)] backdrop-blur">
          <p className="mb-3 text-sm font-semibold uppercase tracking-[0.35em] text-cyan-300">
            About
          </p>
          <h2 className="max-w-xl text-3xl font-semibold leading-tight sm:text-4xl">
            Building clean, useful digital experiences with a portfolio that feels
            like a real website.
          </h2>
          <p className="mt-6 text-base leading-8 text-slate-300 sm:text-lg">
            {data.target_role
              ? `I am ${data.full_name}, a ${data.target_role} focused on building polished interfaces and solving practical problems with modern tools.`
              : data.full_name}
          </p>
          <p className="mt-4 text-base leading-8 text-slate-400 sm:text-lg">
            {data.experience_tasks ||
              "I enjoy turning ideas into responsive, user-friendly products with thoughtful design, solid structure, and attention to detail."}
          </p>

          {highlights.length > 0 && (
            <div className="mt-8 flex flex-wrap gap-3">
              {highlights.map((item) => (
                <span
                  key={item}
                  className="rounded-full border border-cyan-400/20 bg-cyan-400/10 px-4 py-2 text-sm text-cyan-100"
                >
                  {item}
                </span>
              ))}
            </div>
          )}
        </div>

        <div className="grid gap-6">
          <div className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-6 shadow-[0_25px_80px_rgba(4,10,28,0.35)]">
            <p className="text-sm font-semibold uppercase tracking-[0.3em] text-slate-400">
              Skills
            </p>
            <div className="mt-5 flex flex-wrap gap-3">
              {skills.length > 0 ? (
                skills.map((skill) => (
                  <span
                    key={skill}
                    className="rounded-full border border-white/10 bg-white/5 px-4 py-2 text-sm text-slate-200 transition duration-300 hover:-translate-y-1 hover:border-cyan-300/40 hover:bg-cyan-400/10"
                  >
                    {skill}
                  </span>
                ))
              ) : (
                <p className="text-slate-400">Skills will appear here.</p>
              )}
            </div>
          </div>

          <div className="rounded-[2rem] border border-white/10 bg-slate-950/70 p-6 shadow-[0_25px_80px_rgba(4,10,28,0.35)]">
            <p className="text-sm font-semibold uppercase tracking-[0.3em] text-slate-400">
              Experience
            </p>
            <h3 className="mt-4 text-2xl font-semibold text-white">
              {data.experience_role || "Your role"}
            </h3>
            <p className="mt-2 text-cyan-300">
              {data.experience_company || "Your company"}
            </p>
            <p className="mt-4 leading-7 text-slate-300">
              {data.experience_tasks || "Describe your experience and impact here."}
            </p>
            {data.experience_tools && (
              <p className="mt-4 text-sm text-slate-400">
                Tools used: {data.experience_tools}
              </p>
            )}
          </div>
        </div>
      </div>
    </motion.section>
  );
}

export default About;
