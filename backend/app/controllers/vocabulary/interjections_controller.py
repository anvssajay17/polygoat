from typing import Dict, Any
from app.utils.logger import get_logger
from app.services.huggingface_service import HuggingFaceService
from app.prompts.universal_prompt import get_vocabulary_prompt

logger = get_logger(__name__)

class InterjectionsController:
    """
    Controller for handling interjections vocabulary requests.
    """
    
    def __init__(self):
        self.service = HuggingFaceService()
        self.category = "Interjections"
    
    async def get_interjections(self, language: str) -> Dict[str, Any]:
        """
        Get interjections vocabulary for a specific language.
        
        Args:
            language: The target language (e.g., "Spanish", "Telugu", "French")
        
        Returns:
            Dictionary containing interjections vocabulary data
        """
        logger.info(f"Fetching interjections for language: {language}")
        
        formatted_language = language.capitalize() if language else "English"
        prompt = get_vocabulary_prompt(formatted_language, self.category)
        result = await self.service.generate_vocabulary(language, self.category, prompt)
        return result


