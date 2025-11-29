from typing import Dict, Any
from app.utils.logger import get_logger
from app.services.huggingface_service import HuggingFaceService
from app.prompts.universal_prompt import get_vocabulary_prompt

logger = get_logger(__name__)

class ConjunctionsController:
    """
    Controller for handling conjunctions vocabulary requests.
    """
    
    def __init__(self):
        self.service = HuggingFaceService()
        self.category = "Conjunctions"
    
    async def get_conjunctions(self, language: str) -> Dict[str, Any]:
        """
        Get conjunctions vocabulary for a specific language.
        
        Args:
            language: The target language (e.g., "Spanish", "Telugu", "French")
        
        Returns:
            Dictionary containing conjunctions vocabulary data
        """
        logger.info(f"Fetching conjunctions for language: {language}")
        
        formatted_language = language.capitalize() if language else "English"
        prompt = get_vocabulary_prompt(formatted_language, self.category)
        result = await self.service.generate_vocabulary(language, self.category, prompt)
        return result


