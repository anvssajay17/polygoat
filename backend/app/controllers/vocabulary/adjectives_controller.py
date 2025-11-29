from typing import Dict, Any
from app.utils.logger import get_logger
from app.services.huggingface_service import HuggingFaceService
from app.prompts.universal_prompt import get_vocabulary_prompt

logger = get_logger(__name__)

class AdjectivesController:
    """
    Controller for handling adjectives vocabulary requests.
    """
    
    def __init__(self):
        self.service = HuggingFaceService()
        self.category = "Adjectives"
    
    async def get_adjectives(self, language: str) -> Dict[str, Any]:
        """
        Get adjectives vocabulary for a specific language.
        
        Args:
            language: The target language (e.g., "Spanish", "Telugu", "French")
        
        Returns:
            Dictionary containing adjectives vocabulary data
        """
        logger.info(f"Fetching adjectives for language: {language}")
        
        formatted_language = language.capitalize() if language else "English"
        prompt = get_vocabulary_prompt(formatted_language, self.category)
        result = await self.service.generate_vocabulary(language, self.category, prompt)
        return result


