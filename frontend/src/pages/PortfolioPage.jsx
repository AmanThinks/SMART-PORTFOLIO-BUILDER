import { motion } from "framer-motion";
import { Link, useLocation } from "react-router-dom";

const BACKEND_BASE_URL = "http://127.0.0.1:8000";

function PortfolioPage() {
  const location = useLocation();
  const previewHtml = location.state?.previewHtml || "";
  const downloadUrl = location.state?.downloadUrl || "";
  const fileName = location.state?.fileName || "portfolio.html";
  const templateUsed = location.state?.templateUsed || "portfolio";
  const validation = location.state?.validation;

  const downloadHref = downloadUrl ? `${BACKEND_BASE_URL}${downloadUrl}` : "";

  return (
    <div className="min-h-screen bg-[#050816] text-white">
      <nav className="border-b border-white/10 bg-black/40 backdrop-blur">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
          <div>
            <p className="text-sm uppercase text-blue-300">{templateUsed}</p>
            <h1 className="text-2xl font-semibold text-white">Portfolio Preview</h1>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <Link to="/profile" className="btn btn-secondary">
              Back to Edit
            </Link>
            {downloadHref && (
              <a
                href={downloadHref}
                download={fileName}
                target="_blank"
                rel="noreferrer"
                className="btn btn-primary"
              >
                Download Portfolio
              </a>
            )}
          </div>
        </div>
      </nav>

      <section className="mx-auto flex max-w-7xl flex-col gap-6 px-6 py-6">
        {validation && (
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            className="rounded-lg border border-white/10 bg-white/5 px-5 py-4"
          >
            <div className="flex flex-wrap items-center gap-5 text-sm text-slate-200">
              <span>Validation score: {validation.score}</span>
              <span>Status: {validation.is_valid ? "Ready" : "Needs review"}</span>
              {validation.errors?.length > 0 && (
                <span>Notes: {validation.errors.join(", ")}</span>
              )}
            </div>
          </motion.div>
        )}

        <motion.div
          initial={{ opacity: 0, y: 24 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          className="overflow-hidden rounded-lg border border-white/10 bg-white shadow-2xl"
        >
          {previewHtml ? (
            <iframe
              title="Portfolio Preview"
              srcDoc={previewHtml}
              className="h-[85vh] w-full bg-white"
            />
          ) : (
            <div className="p-12 text-center text-slate-600">
              No portfolio preview available yet.
            </div>
          )}
        </motion.div>
      </section>
    </div>
  );
}

export default PortfolioPage;
