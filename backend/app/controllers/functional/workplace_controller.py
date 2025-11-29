class WorkplaceController:
    def __init__(self):
        self.category = "Workplace & Office Communication"
        # Sample static sentences
        self.sentences = [
            {"en": "Please send me the report.", "translated": ""},
            {"en": "I will attend the meeting.", "translated": ""},
            {"en": "Can you review this document?", "translated": ""},
            {"en": "The project deadline is tomorrow.", "translated": ""},
            {"en": "Let's schedule a team call.", "translated": ""},
            {"en": "I need your feedback.", "translated": ""},
            {"en": "Please sign this form.", "translated": ""},
            {"en": "We need to discuss the budget.", "translated": ""},
            {"en": "I will prepare the presentation.", "translated": ""},
            {"en": "Don't forget to submit your timesheet.", "translated": ""}
        ]

    async def get_workplace_office(self, language: str):
        # Here you could optionally translate manually or keep empty
        return {
            "language": language,
            "category": "workplace-office",
            "sentences": self.sentences
        }
