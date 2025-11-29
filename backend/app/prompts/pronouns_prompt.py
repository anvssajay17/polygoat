# def get_pronouns_prompt(language: str) -> str:
#     """
#     Generate a customized prompt for translating pronouns into the target language.
    
#     Args:
#         language: The target language name (e.g., "Spanish", "Telugu", "French")
    
#     Returns:
#         Formatted prompt string for Hugging Face API
#     """
#     prompt = f"""You are an AI translator.

# Translate the following English words into {language} and return a JSON mapping **each English word to its translation**. 

# Words to translate:

# I, you, he, she, it, we, they, me, him, her, us, them,

# mine, yours, his, hers, theirs,

# this, that, these,

# all, some, any, one, none

# Output JSON should be **flat** and structured as follows:

# {{
#   "<english_word>": {{ "english": "<english_word>", "translation": "<word_in_{language}>" }},
#   ...
# }}

# Example for Telugu:

# {{
#   "I": {{ "english": "I", "translation": "నేను" }},
#   "you": {{ "english": "you", "translation": "నువ్వు" }}
# }}

# - Do not include categories or headings.  
# - Output only JSON.  
# - Make sure all words are translated accurately in the target language ({language})."""
    
#     return prompt

