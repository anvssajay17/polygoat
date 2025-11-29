from typing import Dict, Any
from app.utils.logger import get_logger
from app.services.huggingface_service import HuggingFaceService
from app.prompts.universal_prompt import get_vocabulary_prompt

logger = get_logger(__name__)

class VerbsController:
    """
    Controller for handling verbs vocabulary requests.
    """
    
    def __init__(self):
        self.service = HuggingFaceService()
        self.category = "Verbs"
    
    async def get_verbs(self, language: str) -> Dict[str, Any]:
        """
        Get verbs vocabulary for a specific language.
        
        Args:
            language: The target language (e.g., "Spanish", "Telugu", "French")
        
        Returns:
            Dictionary containing verbs vocabulary data
        """
        logger.info(f"Fetching verbs for language: {language}")
        
        # Format language name
        formatted_language = language.capitalize() if language else "English"
        
        # Generate universal prompt
        prompt = get_vocabulary_prompt(formatted_language, self.category)
        
        # Call service to get vocabulary data
        result = await self.service.generate_vocabulary(language, self.category, prompt)
        
        return result


