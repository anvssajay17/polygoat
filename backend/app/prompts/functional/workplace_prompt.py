def get_workplace_prompt(language: str) -> str:
    return f"""
Generate exactly 10 simple workplace & office communication sentences.
Format strictly as JSON with keys being numbers 1–10.

Each item must look like:
"1": {{
    "english": "Where is the meeting room?",
    "translation": "<{language} translation>"
}}

Rules:
- No explanations
- No gender notes
- No grammar descriptions
- Keep sentences short and useful

Only output valid JSON.
"""
