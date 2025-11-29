class WorkplaceController:

    def __init__(self):
        self.service = HuggingFaceService()
        self.category = "Workplace & Office Communication"

    async def get_workplace_office(self, language: str):
        prompt = f"""
        Generate exactly 10 short workplace & office sentences.
        Return JSON ONLY in this format:

        [
          {{ "en": "Please send me the report.", "translated": "<{language}>" }},
          ...
        ]

        Rules:
        - Do NOT include explanations.
        - Keep sentences very simple.
        """

        data = await self.service.generate_json(prompt)

        return {
            "language": language,
            "category": "workplace-office",
            "sentences": data
        }
