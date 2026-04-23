from html import escape


def render_list(items, item_class="pill"):
    return "".join(f'<span class="{item_class}">{escape(item)}</span>' for item in items if item)


def render_bullets(items):
    return "".join(f"<li>{escape(item)}</li>" for item in items if item)


def render_contact_link(label, value, href):
    if not value:
        return ""
    return (
        '<a class="contact-card" href="{href}" target="_blank" rel="noreferrer">'
        "<span>{label}</span>"
        "<strong>{value}</strong>"
        "</a>"
    ).format(href=escape(href), label=escape(label), value=escape(value))


def get_initials(name):
    parts = [part for part in (name or "").split() if part]
    if not parts:
        return "PF"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def generate_devcraft_html(content):
    home = content.get("home", {})
    about = content.get("about", {})
    experience = content.get("experience", {})
    projects = content.get("projects", [])
    project = projects[0] if projects else {}
    education = content.get("education", {})
    contact = content.get("contact", {})
    certifications = content.get("certifications", [])

    name = home.get("name", "Portfolio")
    role = home.get("role", "Portfolio")
    initials = get_initials(name)

    skill_html = render_list(content.get("skills", []))
    soft_skill_html = render_list(about.get("soft_skills", []), "soft-pill")
    tool_html = render_list(experience.get("tools", []), "tool-pill")
    project_stack_html = render_list(project.get("tech_stack", []), "stack-pill")
    feature_html = render_bullets(project.get("features", []))
    task_html = render_bullets(experience.get("tasks", []))
    cert_html = "".join(
        (
            '<div class="timeline-item">'
            f"<h4>{escape(cert.get('name', ''))}</h4>"
            f"<p>{escape(cert.get('issuer', ''))} | {escape(cert.get('year', ''))}</p>"
            "</div>"
        )
        for cert in certifications
    )

    email = contact.get("email", "")
    linkedin = contact.get("linkedin", "")
    github = contact.get("github", "")
    location = contact.get("location", "")

    contact_cards = "".join(
        [
            render_contact_link("Email", email, f"mailto:{email}") if email else "",
            render_contact_link("LinkedIn", linkedin, linkedin) if linkedin else "",
            render_contact_link("GitHub", github, github) if github else "",
        ]
    )

    project_visual_chips = "".join(
        f'<span class="visual-chip">{escape(item)}</span>'
        for item in (project.get("tech_stack", [])[:4] or content.get("skills", [])[:4])
        if item
    )

    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{escape(name)} | {escape(role)}</title>
    <style>
        :root {{
            --bg: #07111f;
            --bg-soft: rgba(10, 19, 37, 0.82);
            --panel: rgba(14, 25, 45, 0.74);
            --panel-strong: rgba(9, 17, 31, 0.92);
            --text: #e8f0ff;
            --muted: #a8b8d8;
            --accent: #67e8f9;
            --accent-strong: #2563eb;
            --line: rgba(154, 191, 255, 0.16);
            --shadow: 0 24px 80px rgba(2, 8, 23, 0.42);
            --hero-glow: radial-gradient(circle at top left, rgba(103, 232, 249, 0.22), transparent 34%), radial-gradient(circle at bottom right, rgba(37, 99, 235, 0.22), transparent 30%);
            --card-hover: rgba(103, 232, 249, 0.08);
        }}

        body.light {{
            --bg: #eff6ff;
            --bg-soft: rgba(255, 255, 255, 0.92);
            --panel: rgba(255, 255, 255, 0.78);
            --panel-strong: rgba(255, 255, 255, 0.96);
            --text: #0f172a;
            --muted: #475569;
            --accent: #0891b2;
            --accent-strong: #2563eb;
            --line: rgba(37, 99, 235, 0.12);
            --shadow: 0 20px 60px rgba(148, 163, 184, 0.2);
            --hero-glow: radial-gradient(circle at top left, rgba(8, 145, 178, 0.12), transparent 30%), radial-gradient(circle at bottom right, rgba(37, 99, 235, 0.14), transparent 28%);
            --card-hover: rgba(8, 145, 178, 0.06);
        }}

        * {{
            box-sizing: border-box;
        }}

        html {{
            scroll-behavior: smooth;
        }}

        body {{
            margin: 0;
            font-family: "Segoe UI", Arial, sans-serif;
            background:
                var(--hero-glow),
                linear-gradient(180deg, var(--bg) 0%, #020817 100%);
            color: var(--text);
            line-height: 1.65;
            transition: background 0.35s ease, color 0.35s ease;
        }}

        a {{
            color: inherit;
            text-decoration: none;
        }}

        .page {{
            max-width: 1180px;
            margin: 0 auto;
            padding: 0 24px 40px;
        }}

        .navbar {{
            position: sticky;
            top: 0;
            z-index: 50;
            backdrop-filter: blur(18px);
            background: rgba(4, 10, 24, 0.62);
            border-bottom: 1px solid var(--line);
        }}

        body.light .navbar {{
            background: rgba(255, 255, 255, 0.72);
        }}

        .navbar-inner {{
            max-width: 1180px;
            margin: 0 auto;
            padding: 16px 24px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 16px;
        }}

        .brand {{
            font-size: 18px;
            font-weight: 700;
            letter-spacing: 0.28em;
            text-transform: uppercase;
        }}

        .nav-links {{
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 10px;
        }}

        .nav-link, .theme-toggle, .cta-link {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            border-radius: 999px;
            border: 1px solid var(--line);
            padding: 11px 18px;
            font-size: 14px;
            font-weight: 600;
            transition: transform 0.25s ease, background 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
        }}

        .nav-link:hover, .theme-toggle:hover, .cta-link:hover {{
            transform: translateY(-2px);
            background: var(--card-hover);
            border-color: rgba(103, 232, 249, 0.45);
            box-shadow: 0 18px 40px rgba(15, 23, 42, 0.18);
        }}

        .theme-toggle {{
            background: transparent;
            color: var(--text);
            cursor: pointer;
        }}

        .hero {{
            padding: 48px 0 22px;
        }}

        .hero-shell {{
            display: grid;
            grid-template-columns: 1.2fr 0.85fr;
            gap: 28px;
            align-items: stretch;
        }}

        .hero-main, .hero-side, .section {{
            background: var(--panel);
            border: 1px solid var(--line);
            border-radius: 28px;
            box-shadow: var(--shadow);
            backdrop-filter: blur(14px);
        }}

        .hero-main {{
            padding: 34px;
            position: relative;
            overflow: hidden;
        }}

        .eyebrow {{
            margin: 0;
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 0.34em;
            text-transform: uppercase;
            color: var(--accent);
        }}

        .hero-grid {{
            display: grid;
            grid-template-columns: 160px 1fr;
            gap: 26px;
            align-items: center;
            margin-top: 18px;
        }}

        .avatar-wrap {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 14px;
        }}

        .avatar {{
            width: 140px;
            height: 140px;
            border-radius: 50%;
            display: grid;
            place-items: center;
            font-size: 42px;
            font-weight: 700;
            color: white;
            background: linear-gradient(135deg, var(--accent), var(--accent-strong));
            box-shadow: 0 20px 50px rgba(37, 99, 235, 0.28);
            border: 4px solid rgba(255, 255, 255, 0.08);
        }}

        .avatar-note {{
            font-size: 12px;
            color: var(--muted);
            text-align: center;
        }}

        .hero-copy h1 {{
            margin: 0;
            font-size: 58px;
            line-height: 1.02;
            letter-spacing: -0.04em;
        }}

        .hero-copy h2 {{
            margin: 12px 0 0;
            color: var(--accent);
            font-size: 24px;
            font-weight: 600;
        }}

        .hero-copy p {{
            margin: 20px 0 0;
            color: var(--muted);
            font-size: 17px;
            white-space: pre-line;
        }}

        .hero-actions {{
            display: flex;
            flex-wrap: wrap;
            gap: 14px;
            margin-top: 24px;
        }}

        .cta-link.primary {{
            background: linear-gradient(135deg, var(--accent), var(--accent-strong));
            color: white;
            border-color: transparent;
        }}

        .hero-side {{
            padding: 28px;
            display: grid;
            gap: 16px;
            align-content: start;
        }}

        .mini-card {{
            border-radius: 20px;
            border: 1px solid var(--line);
            background: var(--panel-strong);
            padding: 18px;
        }}

        .mini-card span, .section-label {{
            display: block;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 0.28em;
            text-transform: uppercase;
            color: var(--accent);
            margin-bottom: 10px;
        }}

        .mini-card strong {{
            display: block;
            font-size: 18px;
            color: var(--text);
        }}

        .mini-card p {{
            margin: 8px 0 0;
            color: var(--muted);
            font-size: 14px;
        }}

        .section-grid {{
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 24px;
            margin-top: 22px;
        }}

        .section {{
            padding: 28px;
        }}

        .section h3 {{
            margin: 0;
            font-size: 32px;
            line-height: 1.15;
        }}

        .section p {{
            margin: 0;
            color: var(--muted);
        }}

        .section-intro {{
            margin-top: 16px;
            font-size: 16px;
            line-height: 1.8;
        }}

        .pill-wrap {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 20px;
        }}

        .pill, .soft-pill, .tool-pill, .stack-pill, .visual-chip {{
            display: inline-flex;
            align-items: center;
            border-radius: 999px;
            border: 1px solid var(--line);
            padding: 9px 14px;
            font-size: 14px;
            font-weight: 500;
        }}

        .pill, .tool-pill {{
            background: rgba(37, 99, 235, 0.12);
        }}

        .soft-pill {{
            background: rgba(148, 163, 184, 0.09);
        }}

        .stack-pill, .visual-chip {{
            background: rgba(103, 232, 249, 0.11);
        }}

        .experience-meta {{
            margin-top: 18px;
            font-size: 18px;
            color: var(--text);
        }}

        .experience-meta strong {{
            color: var(--text);
        }}

        .bullet-list {{
            margin: 18px 0 0 0;
            padding: 0;
            list-style: none;
            display: grid;
            gap: 12px;
        }}

        .bullet-list li {{
            position: relative;
            padding-left: 22px;
            color: var(--muted);
        }}

        .bullet-list li::before {{
            content: "";
            position: absolute;
            left: 0;
            top: 11px;
            width: 10px;
            height: 10px;
            border-radius: 999px;
            background: linear-gradient(135deg, var(--accent), var(--accent-strong));
            box-shadow: 0 0 0 4px rgba(103, 232, 249, 0.12);
        }}

        .project-card {{
            display: grid;
            grid-template-columns: 1.02fr 0.98fr;
            gap: 24px;
            align-items: stretch;
        }}

        .project-visual {{
            min-height: 280px;
            border-radius: 24px;
            border: 1px solid var(--line);
            background:
                linear-gradient(160deg, rgba(103, 232, 249, 0.18), rgba(37, 99, 235, 0.08)),
                linear-gradient(180deg, rgba(255,255,255,0.04), rgba(255,255,255,0.01));
            padding: 22px;
            position: relative;
            overflow: hidden;
        }}

        .project-visual::after {{
            content: "";
            position: absolute;
            inset: auto -40px -40px auto;
            width: 180px;
            height: 180px;
            border-radius: 50%;
            background: rgba(103, 232, 249, 0.14);
            filter: blur(10px);
        }}

        .browser-bar {{
            display: flex;
            align-items: center;
            gap: 8px;
            margin-bottom: 22px;
        }}

        .browser-dot {{
            width: 10px;
            height: 10px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.48);
        }}

        .project-screen {{
            border-radius: 20px;
            background: var(--panel-strong);
            border: 1px solid var(--line);
            padding: 18px;
            position: relative;
            z-index: 1;
        }}

        .project-screen h4 {{
            margin: 0;
            font-size: 22px;
        }}

        .project-screen p {{
            margin: 10px 0 0;
            color: var(--muted);
        }}

        .visual-chip-wrap {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 18px;
        }}

        .project-copy p + p {{
            margin-top: 14px;
        }}

        .contact-grid {{
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 16px;
            margin-top: 22px;
        }}

        .contact-card {{
            display: block;
            border-radius: 20px;
            border: 1px solid var(--line);
            background: var(--panel-strong);
            padding: 18px;
            transition: transform 0.25s ease, border-color 0.25s ease, background 0.25s ease;
        }}

        .contact-card:hover {{
            transform: translateY(-3px);
            border-color: rgba(103, 232, 249, 0.5);
            background: var(--card-hover);
        }}

        .contact-card span {{
            display: block;
            color: var(--accent);
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 0.24em;
            text-transform: uppercase;
            margin-bottom: 8px;
        }}

        .contact-card strong {{
            display: block;
            color: var(--text);
            word-break: break-word;
        }}

        .footer {{
            margin-top: 28px;
            padding: 26px 0 12px;
            color: var(--muted);
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 14px;
            border-top: 1px solid var(--line);
        }}

        .footer strong {{
            color: var(--text);
        }}

        .reveal {{
            opacity: 0;
            transform: translateY(34px);
            transition: opacity 0.7s ease, transform 0.7s ease;
        }}

        .reveal.visible {{
            opacity: 1;
            transform: translateY(0);
        }}

        @media (max-width: 960px) {{
            .hero-shell, .project-card, .section-grid, .contact-grid {{
                grid-template-columns: 1fr;
            }}

            .hero-copy h1 {{
                font-size: 44px;
            }}
        }}

        @media (max-width: 720px) {{
            .navbar-inner {{
                flex-direction: column;
                align-items: stretch;
            }}

            .nav-links {{
                justify-content: center;
            }}

            .hero-grid {{
                grid-template-columns: 1fr;
            }}

            .avatar-wrap {{
                align-items: flex-start;
            }}

            .page {{
                padding-inline: 16px;
            }}

            .hero-main, .hero-side, .section {{
                border-radius: 22px;
                padding: 22px;
            }}
        }}
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="navbar-inner">
            <a href="#home" class="brand">DevCraft</a>
            <div class="nav-links">
                <a class="nav-link" href="#home">Home</a>
                <a class="nav-link" href="#about">About</a>
                <a class="nav-link" href="#projects">Projects</a>
                <a class="nav-link" href="#contact">Contact</a>
                <button class="theme-toggle" id="themeToggle" type="button">Light Mode</button>
            </div>
        </div>
    </nav>

    <div class="page">
        <section class="hero reveal" id="home">
            <div class="hero-shell">
                <div class="hero-main">
                    <p class="eyebrow">Home</p>
                    <div class="hero-grid">
                        <div class="avatar-wrap">
                            <div class="avatar" aria-label="Profile initials">{escape(initials)}</div>
                            <div class="avatar-note">Profile photo area for the user</div>
                        </div>
                        <div class="hero-copy">
                            <h1>{escape(name)}</h1>
                            <h2>{escape(role)}</h2>
                            <p>{escape(home.get("intro", ""))}</p>
                            <div class="hero-actions">
                                <a class="cta-link primary" href="#projects">View Projects</a>
                                <a class="cta-link" href="#contact">Contact Me</a>
                            </div>
                        </div>
                    </div>
                </div>

                <aside class="hero-side">
                    <div class="mini-card">
                        <span>Experience</span>
                        <strong>{escape(experience.get("role", "") or experience.get("level", "") or "Developer")}</strong>
                        <p>{escape(experience.get("company", "") or "Building practical solutions with modern tools.")}</p>
                    </div>
                    <div class="mini-card">
                        <span>Location</span>
                        <strong>{escape(location or "Available remotely")}</strong>
                        <p>Open to opportunities, collaboration, and portfolio-driven work.</p>
                    </div>
                    <div class="mini-card">
                        <span>Education</span>
                        <strong>{escape(education.get("summary", "") or "Education details")}</strong>
                        <p>Learning and growth are part of the story shown on this site.</p>
                    </div>
                </aside>
            </div>
        </section>

        <div class="section-grid">
            <section class="section reveal" id="about">
                <span class="section-label">About</span>
                <h3>Personal intro with a website feel, not a resume block.</h3>
                <p class="section-intro">{escape(about.get("description", ""))}</p>
                <div class="pill-wrap">{soft_skill_html}</div>
                <div class="pill-wrap">{skill_html}</div>
            </section>

            <section class="section reveal">
                <span class="section-label">Experience</span>
                <h3>{escape(experience.get("role", "") or "Experience Spotlight")}</h3>
                <p class="experience-meta"><strong>{escape(experience.get("company", ""))}</strong></p>
                <p class="section-intro">{escape(experience.get("summary", ""))}</p>
                <ul class="bullet-list">{task_html}</ul>
                <div class="pill-wrap">{tool_html}</div>
            </section>
        </div>

        <section class="section reveal" id="projects" style="margin-top: 24px;">
            <span class="section-label">Projects</span>
            <h3>Featured work presented like a product showcase.</h3>
            <div class="project-card" style="margin-top: 24px;">
                <div class="project-visual">
                    <div class="browser-bar">
                        <span class="browser-dot"></span>
                        <span class="browser-dot"></span>
                        <span class="browser-dot"></span>
                    </div>
                    <div class="project-screen">
                        <h4>{escape(project.get("title", "") or "Project Title")}</h4>
                        <p>{escape(project.get("description", "") or "A polished project visual card area for the portfolio.")}</p>
                        <div class="visual-chip-wrap">{project_visual_chips}</div>
                    </div>
                </div>

                <div class="project-copy">
                    <p><strong>Problem:</strong> {escape(project.get("problem", "") or "Project challenge")}</p>
                    <p><strong>Overview:</strong> {escape(project.get("description", "") or "Project summary")}</p>
                    <div class="pill-wrap">{project_stack_html}</div>
                    <ul class="bullet-list">{feature_html}</ul>
                </div>
            </div>
        </section>

        <div class="section-grid">
            <section class="section reveal">
                <span class="section-label">Education</span>
                <h3>Background</h3>
                <p class="section-intro">{escape(education.get("summary", "") or "Education details can appear here.")}</p>
            </section>

            <section class="section reveal">
                <span class="section-label">Certifications</span>
                <h3>Growth & learning</h3>
                <div style="margin-top: 18px;">
                    {cert_html or '<p>Certifications can be added here as the profile grows.</p>'}
                </div>
            </section>
        </div>

        <section class="section reveal" id="contact" style="margin-top: 24px;">
            <span class="section-label">Contact</span>
            <h3>Let&apos;s connect through a proper website footer and contact section.</h3>
            <p class="section-intro">This contact area is designed to feel like part of a modern personal site, with clear actions and stronger presentation.</p>
            <div class="contact-grid">
                {contact_cards or '<div class="contact-card"><span>Contact</span><strong>Contact details will appear here.</strong></div>'}
                <div class="contact-card">
                    <span>Location</span>
                    <strong>{escape(location or "Location not provided")}</strong>
                </div>
            </div>
        </section>

        <footer class="footer">
            <div>
                <strong>{escape(name)}</strong><br />
                <span>{escape(role)}</span>
            </div>
            <div>
                <span>{escape(email or "Email not provided")}</span>
            </div>
        </footer>
    </div>

    <script>
        (function () {{
            var toggle = document.getElementById("themeToggle");
            var body = document.body;
            var savedTheme = localStorage.getItem("devcraft-theme");

            function applyTheme(theme) {{
                var isLight = theme === "light";
                body.classList.toggle("light", isLight);
                if (toggle) {{
                    toggle.textContent = isLight ? "Dark Mode" : "Light Mode";
                }}
                localStorage.setItem("devcraft-theme", theme);
            }}

            applyTheme(savedTheme || "dark");

            if (toggle) {{
                toggle.addEventListener("click", function () {{
                    applyTheme(body.classList.contains("light") ? "dark" : "light");
                }});
            }}

            var observer = new IntersectionObserver(
                function (entries) {{
                    entries.forEach(function (entry) {{
                        if (entry.isIntersecting) {{
                            entry.target.classList.add("visible");
                        }}
                    }});
                }},
                {{ threshold: 0.18 }}
            );

            document.querySelectorAll(".reveal").forEach(function (element) {{
                observer.observe(element);
            }});
        }})();
    </script>
</body>
</html>
"""
