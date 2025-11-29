from typing import Dict, Any
from app.utils.logger import get_logger
from app.services.huggingface_service import HuggingFaceService

logger = get_logger(__name__)

class EducationController:
    """
    Controller for handling education & learning functional skills requests.
    """

    def __init__(self):
        self.service = HuggingFaceService()
        self.category = "Education & Learning"

    async def get_education_learning(self, language: str) -> Dict[str, Any]:
        """
        Get education & learning functional skills for a specific language.
        """
        logger.info(f"Fetching Education & Learning for language: {language}")

        prompt = f"""
        Generate functional language examples for the category: Education & Learning.
        Language: {language}

        Provide:
        - English sentence
        - Translation
        - Only useful classroom / study / learning conversations.
        """

        try:
            result = await self.service.generate_functional(language, self.category, prompt)
            return {
                "language": language,
                "category": self.category,
                "data": result
            }

        except Exception as e:
            logger.error(f"Error in EducationController: {str(e)}")
            raise
