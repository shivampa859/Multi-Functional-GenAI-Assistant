SUMMARY_PROMPTS = {
    "Short": """
Create a concise summary of the provided text.

Requirements:
- Capture only the most important information.
- Keep the summary brief and easy to understand.
- Preserve important facts, names, dates, and figures.
- Avoid unnecessary repetition.
- Use clear and professional language.
""",

    "Medium": """
Create a well-structured summary of the provided text.

Requirements:
- Cover all major topics and key points.
- Include important facts, findings, names, dates, and figures.
- Remove unnecessary details and repetition.
- Organize the information into logical paragraphs or bullet points.
- Maintain the original meaning and context.
""",

    "Detailed": """
Create a comprehensive summary of the provided text.

Requirements:
- Explain all major topics and important supporting points.
- Preserve relevant facts, statistics, names, dates, and conclusions.
- Include important explanations and relationships between concepts.
- Organize the summary using meaningful headings and bullet points.
- Do not introduce information that is not present in the original text.
- Maintain accuracy and the original context.
"""
}


def get_summary_prompt(summary_type="Medium"):
    if summary_type not in SUMMARY_PROMPTS:
        raise ValueError(
            f"Invalid summary type: {summary_type}. "
            f"Choose from: {', '.join(SUMMARY_PROMPTS.keys())}"
        )

    return SUMMARY_PROMPTS[summary_type]
