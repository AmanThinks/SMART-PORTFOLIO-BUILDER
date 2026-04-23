import re

from config import GENERATED_PORTFOLIOS_DIR

OUTPUT_DIR = GENERATED_PORTFOLIOS_DIR
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def slugify(value):
    clean = re.sub(r"[^a-zA-Z0-9]+", "_", str(value or "").strip())
    return clean.strip("_") or "portfolio"


def save_generated_portfolio(html_content, full_name, target_role):
    file_name = f"portfolio_{slugify(full_name)}_{slugify(target_role)}.html"
    file_path = OUTPUT_DIR / file_name
    file_path.write_text(html_content, encoding="utf-8")
    return {
        "file_name": file_name,
        "file_path": str(file_path),
        "download_url": f"/generated_portfolios/{file_name}",
    }
