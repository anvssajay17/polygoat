from typing import Dict, Any
from app.utils.logger import get_logger
from app.services.huggingface_service import HuggingFaceService
from app.prompts.universal_prompt import get_vocabulary_prompt

logger = get_logger(__name__)

class PronounsController:
    """
    Controller for handling pronouns vocabulary requests.
    """
    
    def __init__(self):
        self.service = HuggingFaceService()
        self.category = "Pronouns"
    
    async def get_pronouns(self, language: str) -> Dict[str, Any]:
        """
        Get pronouns vocabulary for a specific language.
        
        Args:
            language: The target language (e.g., "Spanish", "Telugu", "French")
        
        Returns:
            Dictionary containing pronouns vocabulary data
        """
        logger.info(f"Fetching pronouns for language: {language}")
        
        # Format language name (capitalize first letter)
        formatted_language = language.capitalize() if language else "English"
        
        # Generate universal prompt for pronouns
        prompt = get_vocabulary_prompt(formatted_language, self.category)
        
        # Call service to get vocabulary data
        result = await self.service.generate_vocabulary(language, self.category, prompt)
        
        return result


