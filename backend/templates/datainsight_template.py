from html import escape


def render_list(items, item_class="tag"):
    return "".join(f'<span class="{item_class}">{escape(item)}</span>' for item in items if item)


def render_features(items):
    return "".join(f"<li>{escape(item)}</li>" for item in items if item)


def generate_datainsight_html(content):
    home = content.get("home", {})
    about = content.get("about", {})
    experience = content.get("experience", {})
    project = (content.get("projects") or [{}])[0]
    education = content.get("education", {})
    contact = content.get("contact", {})
    certifications = content.get("certifications", [])

    skills_html = render_list(content.get("skills", []))
    tools_html = render_list(experience.get("tools", []))
    stack_html = render_list(project.get("tech_stack", []), "stack")
    cert_html = "".join(
        (
            '<div class="metric-card">'
            f"<strong>{escape(cert.get('name', ''))}</strong>"
            f"<span>{escape(cert.get('issuer', ''))}</span>"
            f"<small>{escape(cert.get('year', ''))}</small>"
            "</div>"
        )
        for cert in certifications
    )

    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{escape(home.get("name", "Portfolio"))} | Data Portfolio</title>
    <style>
        * {{
            box-sizing: border-box;
        }}
        body {{
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f3f8ff;
            color: #10233f;
        }}
        .page {{
            max-width: 1120px;
            margin: 0 auto;
            padding: 32px 20px 56px;
        }}
        .hero {{
            background: linear-gradient(135deg, #2157a6, #2d90c5);
            color: white;
            border-radius: 8px;
            padding: 32px;
            margin-bottom: 20px;
        }}
        .hero h1 {{
            margin: 0 0 10px;
            font-size: 44px;
        }}
        .hero h2 {{
            margin: 0 0 16px;
            font-size: 22px;
            font-weight: 600;
        }}
        .hero p {{
            margin: 0;
            max-width: 700px;
        }}
        .grid {{
            display: grid;
            grid-template-columns: 1.15fr 0.85fr;
            gap: 20px;
        }}
        .panel {{
            background: white;
            border-radius: 8px;
            padding: 24px;
            box-shadow: 0 18px 40px rgba(16, 35, 63, 0.08);
        }}
        .panel h3 {{
            margin: 0 0 16px;
            color: #2157a6;
            font-size: 15px;
            text-transform: uppercase;
        }}
        .tag-wrap {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }}
        .tag, .stack {{
            display: inline-flex;
            padding: 8px 12px;
            border-radius: 8px;
            font-size: 14px;
        }}
        .tag {{
            background: #e7f1ff;
            color: #1b4a8f;
        }}
        .stack {{
            background: #0f2545;
            color: white;
        }}
        .metrics {{
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 12px;
            margin-top: 18px;
        }}
        .metric-card {{
            background: #f7fbff;
            border: 1px solid #d4e5ff;
            border-radius: 8px;
            padding: 14px;
            display: flex;
            flex-direction: column;
            gap: 6px;
        }}
        .chart {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            align-items: end;
            gap: 10px;
            height: 220px;
            margin-top: 18px;
        }}
        .bar {{
            border-radius: 8px 8px 0 0;
            background: linear-gradient(180deg, #52b3ff, #2157a6);
        }}
        ul {{
            margin: 14px 0 0 18px;
            padding: 0;
        }}
        li {{
            margin-bottom: 8px;
        }}
        @media (max-width: 860px) {{
            .grid {{
                grid-template-columns: 1fr;
            }}
            .metrics {{
                grid-template-columns: 1fr;
            }}
            .hero h1 {{
                font-size: 36px;
            }}
        }}
    </style>
</head>
<body>
    <div class="page">
        <section class="hero">
            <h1>{escape(home.get("name", ""))}</h1>
            <h2>{escape(home.get("role", ""))}</h2>
            <p>{escape(home.get("intro", ""))}</p>
        </section>

        <div class="grid">
            <div style="display: grid; gap: 20px;">
                <section class="panel">
                    <h3>Profile Summary</h3>
                    <p>{escape(about.get("description", ""))}</p>
                    <div class="tag-wrap" style="margin-top: 18px;">{skills_html}</div>
                </section>

                <section class="panel">
                    <h3>Experience Snapshot</h3>
                    <p><strong>{escape(experience.get("role", ""))}</strong> at {escape(experience.get("company", ""))}</p>
                    <p style="margin-top: 12px;">{escape(experience.get("summary", ""))}</p>
                    <ul>{render_features(experience.get("tasks", []))}</ul>
                    <div class="tag-wrap" style="margin-top: 18px;">{tools_html}</div>
                </section>

                <section class="panel">
                    <h3>Project Analysis</h3>
                    <p><strong>{escape(project.get("title", ""))}</strong></p>
                    <p style="margin-top: 12px;">{escape(project.get("problem", ""))}</p>
                    <p style="margin-top: 12px;">{escape(project.get("description", ""))}</p>
                    <div class="tag-wrap" style="margin-top: 18px;">{stack_html}</div>
                    <ul>{render_features(project.get("features", []))}</ul>
                </section>
            </div>

            <div style="display: grid; gap: 20px;">
                <section class="panel">
                    <h3>Performance View</h3>
                    <div class="chart">
                        <div class="bar" style="height: 58%;"></div>
                        <div class="bar" style="height: 82%;"></div>
                        <div class="bar" style="height: 67%;"></div>
                        <div class="bar" style="height: 76%;"></div>
                    </div>
                </section>

                <section class="panel">
                    <h3>Education</h3>
                    <p>{escape(education.get("summary", ""))}</p>
                </section>

                <section class="panel">
                    <h3>Contact</h3>
                    <p>{escape(contact.get("email", ""))}</p>
                    <p>{escape(contact.get("linkedin", ""))}</p>
                    <p>{escape(contact.get("github", "") or "GitHub not provided")}</p>
                    <p>{escape(contact.get("location", "") or "Location not provided")}</p>
                </section>

                <section class="panel">
                    <h3>Certifications</h3>
                    <div class="metrics">
                        {cert_html or '<div class="metric-card"><strong>Open</strong><span>Add certifications to strengthen your profile.</span><small>Any time</small></div>'}
                    </div>
                </section>
            </div>
        </div>
    </div>
</body>
</html>
"""
