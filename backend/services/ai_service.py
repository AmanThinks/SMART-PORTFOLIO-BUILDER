# services/ai_service.py

from openai import OpenAI

from config import GROK_MODEL, XAI_API_KEY, XAI_BASE_URL


if not XAI_API_KEY:
    raise ValueError("XAI_API_KEY not found in .env file")

client = OpenAI(
    api_key=XAI_API_KEY,
    base_url=XAI_BASE_URL,
    timeout=120.0,
)


def generate_ai_content(prompt):
    try:
        response = client.chat.completions.create(
            model=GROK_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You write concise, professional portfolio content. "
                        "Return only the requested text without markdown headings."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            max_tokens=500,
        )

        content = response.choices[0].message.content

        if content:
            return content.strip()

        print("Empty Grok response")
        return fallback_content(prompt)

    except Exception as e:
        print("Grok AI error:", e)
        return fallback_content(prompt)


def fallback_content(prompt):
    prompt = prompt.lower()

    if "introduction" in prompt or "home" in prompt:
        return (
            "A highly motivated professional with a strong foundation in modern technologies, "
            "focused on building scalable solutions and delivering impactful results."
        )

    elif "about" in prompt:
        return (
            "A dedicated and growth-oriented individual with strong analytical thinking and a commitment "
            "to continuous learning and professional excellence. Passionate about solving real-world problems."
        )

    elif "experience" in prompt:
        return (
            "Gained practical experience by applying technical skills to solve real-world problems while "
            "ensuring efficiency, accuracy, and scalability in all solutions."
        )

    elif "project" in prompt:
        return (
            "Developed a project focused on solving real-world challenges using modern technologies, "
            "with emphasis on performance, usability, and maintainability."
        )

    return "Professional content generated successfully."
