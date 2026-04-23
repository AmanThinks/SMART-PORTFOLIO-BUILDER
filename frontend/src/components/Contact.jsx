import { motion } from "framer-motion";

function Contact({ data }) {
  const links = [
    { label: "Email", href: data.email ? `mailto:${data.email}` : "", value: data.email },
    { label: "LinkedIn", href: data.linkedin_url, value: data.linkedin_url },
    { label: "GitHub", href: data.github_url, value: data.github_url },
  ].filter((item) => item.value);

  return (
    <motion.section
      id="contact"
      className="px-6 py-20 text-white sm:px-10"
      initial={{ opacity: 0, y: 50 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, amount: 0.25 }}
      transition={{ duration: 0.65, ease: "easeOut" }}
    >
      <div className="mx-auto max-w-6xl rounded-[2rem] border border-white/10 bg-[linear-gradient(135deg,rgba(15,23,42,0.95),rgba(8,47,73,0.92))] p-8 shadow-[0_25px_80px_rgba(4,10,28,0.45)] sm:p-10">
        <p className="text-sm font-semibold uppercase tracking-[0.35em] text-cyan-300">
          Contact
        </p>
        <div className="mt-5 grid gap-8 lg:grid-cols-[1fr_1fr] lg:items-start">
          <div>
            <h2 className="text-3xl font-semibold sm:text-4xl">
              Let&apos;s build something strong together.
            </h2>
            <p className="mt-4 max-w-xl text-base leading-8 text-slate-300 sm:text-lg">
              Reach out for collaboration, freelance work, internships, or web
              development opportunities. This section now looks and behaves like a
              real website contact block.
            </p>
          </div>

          <div className="grid gap-4">
            {links.length > 0 ? (
              links.map((item) => (
                <a
                  key={item.label}
                  href={item.href}
                  className="rounded-2xl border border-white/10 bg-white/5 px-5 py-4 transition duration-300 hover:-translate-y-1 hover:border-cyan-300/40 hover:bg-cyan-400/10"
                >
                  <p className="text-sm uppercase tracking-[0.2em] text-slate-400">
                    {item.label}
                  </p>
                  <p className="mt-2 break-all text-white">{item.value}</p>
                </a>
              ))
            ) : (
              <p className="text-slate-300">Contact details will appear here.</p>
            )}

            {data.location && (
              <div className="rounded-2xl border border-white/10 bg-white/5 px-5 py-4">
                <p className="text-sm uppercase tracking-[0.2em] text-slate-400">
                  Location
                </p>
                <p className="mt-2 text-white">{data.location}</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </motion.section>
  );
}

export default Contact;
