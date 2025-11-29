from typing import Dict, Any, Optional
import json
import httpx
from fastapi import HTTPException
from app.config.settings import get_settings
from app.utils.logger import get_logger
import re
import asyncio

logger = get_logger(__name__)

class HuggingFaceService:
    """
    Service for interacting with Hugging Face Router API (OpenAI-compatible).
    Provides methods to generate vocabulary for any category.
    """

    ROUTER_API_URL = "https://router.huggingface.co/v1"

    FALLBACK_MODELS = [
        "Qwen/Qwen2.5-72B-Instruct",
        "meta-llama/Llama-3.2-3B-Instruct",
        "meta-llama/Llama-3.1-8B-Instruct",
        "mistralai/Mistral-7B-Instruct-v0.3",
    ]

    def __init__(self):
        settings = get_settings()
        self.api_key = settings.HUGGINGFACE_API_KEY
        self.model_name = settings.HUGGINGFACE_MODEL

        if not self.api_key:
            logger.warning(
                "HUGGINGFACE_API_KEY not found. API calls will fail."
            )

        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        self.timeout = 120.0

    async def _call_huggingface_api(
        self,
        prompt: str,
        model_name: Optional[str] = None,
        max_retries: int = 2
    ) -> Dict[str, Any]:

        if not self.api_key:
            raise ValueError("HUGGINGFACE_API_KEY is not set.")

        model = model_name or self.model_name
        models_to_try = [model]
        if model not in self.FALLBACK_MODELS:
            models_to_try.extend(self.FALLBACK_MODELS)

        url = f"{self.ROUTER_API_URL}/chat/completions"
        last_error = None

        for attempt_model in models_to_try:
            payload = {
                "model": attempt_model,
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant that generates JSON responses."},
                    {"role": "user", "content": prompt}
                ],
                "max_tokens": 2000,
                "temperature": 0.7,
                "stream": False
            }

            async with httpx.AsyncClient(timeout=self.timeout) as client:
                for retry in range(max_retries + 1):
                    try:
                        response = await client.post(url, headers=self.headers, json=payload)
                        if response.status_code != 200:
                            last_error = f"{response.status_code} - {response.text}"
                            break
                        return response.json()
                    except httpx.TimeoutException:
                        last_error = "Request timed out, retrying..."
                        await asyncio.sleep(5)
                        continue
                    except Exception as e:
                        last_error = str(e)
                        break

        raise HTTPException(
            status_code=500,
            detail=f"All Hugging Face models failed. Last error: {last_error}"
        )

    def _fix_json(self, json_str: str) -> str:
        """Fix common JSON issues: trailing commas, missing commas."""
        json_str = re.sub(r',\s*}', '}', json_str)
        json_str = re.sub(r',\s*]', ']', json_str)
        json_str = re.sub(r'}\s*"', '},"', json_str)
        json_str = ''.join(c for c in json_str if ord(c) >= 32 or c in '\n\r\t')
        return json_str

    def _extract_json_from_response(self, response: Dict[str, Any]) -> Dict[str, Any]:
        """Extract and parse JSON from Hugging Face API response."""
        try:
            text = ""
            if isinstance(response, dict) and "choices" in response:
                if response["choices"]:
                    choice = response["choices"][0]
                    text = choice.get("message", {}).get("content", "") or choice.get("text", "")
            else:
                text = str(response)

            text = text.strip()
            if text.startswith("```json"):
                text = text[7:]
            elif text.startswith("```"):
                text = text[3:]
            if text.endswith("```"):
                text = text[:-3]
            text = text.strip()

            try:
                return json.loads(text)
            except json.JSONDecodeError:
                # Try to extract JSON object
                start_idx = text.find("{")
                end_idx = text.rfind("}") + 1
                if start_idx >= 0 and end_idx > start_idx:
                    json_str = text[start_idx:end_idx]
                    json_str = self._fix_json(json_str)
                    return json.loads(json_str)
                raise ValueError(f"Failed to parse JSON: {text[:100]}...")

        except Exception as e:
            raise ValueError(f"Error extracting JSON: {str(e)}")

    async def generate_vocabulary(self, language: str, category: str, prompt: str) -> Dict[str, Any]:
        """
        Main method to generate vocabulary.
        This replaces your previous `generate_vocabulary` and works with controllers as-is.
        """
        logger.info(f"Generating vocabulary for {language} - {category}")
        response = await self._call_huggingface_api(prompt)
        data = self._extract_json_from_response(response)
        return {"language": language, "category": category, "data": data, "success": True}

 