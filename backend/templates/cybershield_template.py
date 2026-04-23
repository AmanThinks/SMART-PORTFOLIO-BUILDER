from html import escape


def render_lines(items, prefix=">"):
    return "".join(f"<p>{prefix} {escape(item)}</p>" for item in items if item)


def generate_cybershield_html(content):
    home = content.get("home", {})
    about = content.get("about", {})
    experience = content.get("experience", {})
    project = (content.get("projects") or [{}])[0]
    education = content.get("education", {})
    contact = content.get("contact", {})
    certifications = content.get("certifications", [])

    skill_lines = render_lines(content.get("skills", []))
    tool_lines = render_lines(experience.get("tools", []))
    task_lines = render_lines(experience.get("tasks", []))
    feature_lines = render_lines(project.get("features", []))
    cert_lines = "".join(
        f"<p>> {escape(cert.get('name', ''))} | {escape(cert.get('issuer', ''))} | {escape(cert.get('year', ''))}</p>"
        for cert in certifications
    )

    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{escape(home.get("name", "Portfolio"))} | Cyber Portfolio</title>
    <style>
        * {{
            box-sizing: border-box;
        }}
        body {{
            margin: 0;
            font-family: Consolas, monospace;
            background: #02070c;
            color: #9dffd9;
            overflow-x: hidden;
        }}
        canvas {{
            position: fixed;
            inset: 0;
            z-index: 0;
        }}
        .shell {{
            position: relative;
            z-index: 1;
            max-width: 1100px;
            margin: 0 auto;
            padding: 40px 20px 64px;
        }}
        .hero, .panel {{
            border: 1px solid rgba(0, 255, 159, 0.32);
            background: rgba(1, 10, 12, 0.84);
            box-shadow: 0 0 18px rgba(0, 255, 159, 0.12);
            border-radius: 8px;
        }}
        .hero {{
            padding: 28px;
            margin-bottom: 20px;
        }}
        .hero h1 {{
            margin: 0 0 8px;
            font-size: 42px;
            color: #e3fff4;
        }}
        .hero h2 {{
            margin: 0 0 16px;
            font-size: 20px;
            color: #67ffc3;
        }}
        .hero p {{
            margin: 0;
            white-space: pre-line;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 20px;
        }}
        .panel {{
            padding: 20px;
        }}
        .panel h3 {{
            margin: 0 0 14px;
            color: #e3fff4;
            font-size: 15px;
        }}
        .panel p {{
            margin: 0 0 10px;
            word-break: break-word;
        }}
        @media (max-width: 860px) {{
            .grid {{
                grid-template-columns: 1fr;
            }}
            .hero h1 {{
                font-size: 34px;
            }}
        }}
    </style>
</head>
<body>
    <canvas id="matrix"></canvas>
    <div class="shell">
        <section class="hero">
            <h1>{escape(home.get("name", ""))}</h1>
            <h2>{escape(home.get("role", ""))}</h2>
            <p>{escape(home.get("intro", ""))}</p>
        </section>

        <div class="grid">
            <section class="panel">
                <h3>> Mission Brief</h3>
                <p>{escape(about.get("description", ""))}</p>
            </section>

            <section class="panel">
                <h3>> Skill Matrix</h3>
                {skill_lines}
            </section>

            <section class="panel">
                <h3>> Experience Log</h3>
                <p>> Role: {escape(experience.get("role", ""))}</p>
                <p>> Company: {escape(experience.get("company", ""))}</p>
                <p>> Summary: {escape(experience.get("summary", ""))}</p>
                {task_lines}
                {tool_lines}
            </section>

            <section class="panel">
                <h3>> Project File</h3>
                <p>> Name: {escape(project.get("title", ""))}</p>
                <p>> Problem: {escape(project.get("problem", ""))}</p>
                <p>> Summary: {escape(project.get("description", ""))}</p>
                {feature_lines}
            </section>

            <section class="panel">
                <h3>> Education</h3>
                <p>> {escape(education.get("summary", ""))}</p>
            </section>

            <section class="panel">
                <h3>> Contact</h3>
                <p>> Email: {escape(contact.get("email", ""))}</p>
                <p>> LinkedIn: {escape(contact.get("linkedin", ""))}</p>
                <p>> GitHub: {escape(contact.get("github", "") or "Not provided")}</p>
                <p>> Location: {escape(contact.get("location", "") or "Not provided")}</p>
                {cert_lines or "<p>> Certifications pending upload</p>"}
            </section>
        </div>
    </div>

    <script>
    const canvas = document.getElementById("matrix");
    const ctx = canvas.getContext("2d");

    function sizeCanvas() {{
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }}

    sizeCanvas();
    window.addEventListener("resize", sizeCanvas);

    const letters = "01";
    const fontSize = 14;
    let columns = Math.floor(canvas.width / fontSize);
    let drops = Array(columns).fill(1);

    function resetColumns() {{
        columns = Math.floor(canvas.width / fontSize);
        drops = Array(columns).fill(1);
    }}

    window.addEventListener("resize", resetColumns);

    function draw() {{
        ctx.fillStyle = "rgba(2, 7, 12, 0.06)";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.fillStyle = "#00ff9f";
        ctx.font = fontSize + "px monospace";

        for (let i = 0; i < drops.length; i++) {{
            const text = letters[Math.floor(Math.random() * letters.length)];
            ctx.fillText(text, i * fontSize, drops[i] * fontSize);
            if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {{
                drops[i] = 0;
            }}
            drops[i]++;
        }}
    }}

    setInterval(draw, 35);
    </script>
</body>
</html>
"""
