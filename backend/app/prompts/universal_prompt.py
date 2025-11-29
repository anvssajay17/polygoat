"""
Universal prompt generator for all vocabulary categories and languages.
"""

# Vocabulary words for each category
VOCABULARY_DATA = {
    "Pronouns": [
        "I", "you", "he", "she", "it", "we", "they",
        "me", "him", "her", "us", "them",
        "mine", "yours", "his", "hers", "theirs", "ours",
        "this", "that", "these", "those",
        "all", "some", "any", "one", "none", "each", "every"
    ],
    "Verbs": [
        "be", "have", "do", "say", "go", "get", "make", "know", "think", "take",
        "see", "come", "want", "use", "find", "give", "tell", "work", "call",
        "try", "ask", "need", "feel", "become", "leave", "put", "mean", "keep",
        "let", "begin", "seem", "help", "show", "hear", "play", "run", "move",
        "live", "believe", "bring", "happen", "write", "sit", "stand", "lose",
        "pay", "meet", "include", "continue", "set", "learn", "change", "lead",
        "understand", "watch", "follow", "stop", "create", "speak", "read",
        "allow", "add", "spend", "grow", "open", "walk", "win", "offer", "remember",
        "love", "consider", "appear", "buy", "wait", "serve", "die", "send",
        "build", "stay", "fall", "cut", "reach", "kill", "raise"
    ],
    "Adjectives": [
        "good", "new", "first", "last", "long", "great", "little", "own", "other",
        "old", "right", "big", "high", "small", "large", "early", "young", "important",
        "few", "public", "bad", "same", "able", "human", "local", "late", "hard",
        "major", "better", "economic", "strong", "possible", "whole", "free", "military",
        "true", "federal", "international", "full", "special", "easy", "clear", "recent",
        "certain", "personal", "open", "red", "difficult", "available", "likely", "short",
        "single", "medical", "current", "wrong", "private", "past", "foreign", "fine",
        "common", "poor", "natural", "significant", "similar", "hot", "dead", "central",
        "happy", "serious", "ready", "simple", "left", "physical", "general", "environmental",
        "financial", "blue", "democratic", "dark", "various", "entire", "close", "legal",
        "religious", "cold", "final", "main", "green", "nice", "huge", "popular",
        "traditional", "cultural"
    ],
    "Adverbs": [
        "not", "also", "very", "often", "however", "too", "usually", "really", "early",
        "never", "always", "sometimes", "together", "likely", "simply", "generally",
        "instead", "actually", "again", "rather", "almost", "especially", "ever",
        "quickly", "probably", "already", "below", "directly", "elsewhere", "certainly",
        "else", "similarly", "ultimately", "above", "relatively", "recently", "fairly",
        "primarily", "completely", "finally", "mostly", "naturally", "nearly", "necessarily",
        "previously", "rarely", "regularly", "closely", "effectively", "initially", "normally",
        "originally", "perfectly", "physically", "possibly", "precisely", "properly",
        "quickly", "rapidly", "readily", "recently", "regularly", "relatively", "roughly",
        "seriously", "significantly", "similarly", "simply", "slightly", "slowly",
        "somewhat", "specifically", "strongly", "successfully", "suddenly", "sufficiently",
        "surely", "terribly", "thoroughly", "totally", "truly", "typically", "ultimately",
        "unfortunately", "usually", "utterly", "very", "virtually", "widely", "wildly"
    ],
    "Prepositions": [
        "of", "in", "to", "for", "with", "on", "at", "from", "by", "about",
        "into", "through", "during", "including", "against", "among", "throughout",
        "despite", "towards", "upon", "concerning", "to", "of", "in", "for", "on",
        "with", "at", "by", "from", "up", "about", "into", "through", "during",
        "including", "against", "among", "throughout", "despite", "towards", "upon",
        "concerning", "across", "behind", "beyond", "but", "except", "minus", "near",
        "plus", "round", "since", "than", "under", "until", "via", "within", "without"
    ],
    "Articles & Determiners": [
        "the", "a", "an", "this", "that", "these", "those", "all", "both",
        "each", "every", "either", "neither", "some", "any", "no", "many", "much",
        "more", "most", "few", "little", "fewer", "less", "several", "enough",
        "other", "another", "such", "what", "which", "whose"
    ],
    "Conjunctions": [
        "and", "or", "but", "nor", "for", "yet", "so", "because", "since",
        "although", "though", "while", "if", "unless", "until", "when", "where",
        "wherever", "after", "before", "once", "as", "than", "that", "whether",
        "while", "how", "why", "whereas", "wherever", "whenever", "whoever",
        "whatever", "whichever", "however", "therefore", "moreover", "furthermore",
        "nevertheless", "nonetheless", "otherwise", "instead", "meanwhile", "consequently"
    ],
    "Interjections": [
        "oh", "ah", "wow", "oops", "ouch", "yay", "hurray", "bravo", "hooray",
        "alas", "phew", "ugh", "ew", "yuck", "yum", "yikes", "whoa", "aha",
        "hmm", "huh", "shh", "psst", "hey", "hi", "hello", "goodbye", "bye",
        "thanks", "thank you", "please", "sorry", "excuse me", "congratulations",
        "well done", "good job", "amen", "hallelujah", "bless you", "cheers"
    ]
}


def get_vocabulary_prompt(language: str, category: str, batch_start: int = 0, batch_size: int = None) -> str:
    """
    Generate a universal prompt for any vocabulary category and language.
    Supports batching for large word lists.
    
    Args:
        language: The target language name (e.g., "Spanish", "Telugu", "French", "Hindi")
        category: The vocabulary category (e.g., "Pronouns", "Verbs", "Adjectives")
        batch_start: Starting index for batch processing
        batch_size: Number of words to process in this batch (None = all words)
    
    Returns:
        Formatted prompt string for Hugging Face API
    """
    # Get words for this category
    words = VOCABULARY_DATA.get(category, [])
    
    if not words:
        raise ValueError(f"Unknown category: {category}")
    
    # Get the batch of words (or all if batch_size is None)
    if batch_size is None:
        words_batch = words[batch_start:]
    else:
        batch_end = min(batch_start + batch_size, len(words))
        words_batch = words[batch_start:batch_end]
    
    if not words_batch:
        raise ValueError(f"No words in batch starting at index {batch_start}")
    
    words_list = ", ".join(words_batch)
    
    prompt = f"""Translate English {category.lower()} to {language} transliteration (romanized form). Return JSON only.

Words: {words_list}

Format - 2 fields only:
{{"key1":{{"english":"word1","transliteration":"key1"}},"key2":{{"english":"word2","transliteration":"key2"}}}}

Telugu example:
{{"nenu":{{"english":"I","transliteration":"nenu"}},"nuvvu":{{"english":"you","transliteration":"nuvvu"}},"atanu":{{"english":"he","transliteration":"atanu"}}}}

Spanish example:
{{"yo":{{"english":"I","transliteration":"yo"}},"tu":{{"english":"you","transliteration":"tu"}},"el":{{"english":"he","transliteration":"el"}}}}

Return ONLY the JSON object. No text before or after. Start with {{ end with }}.

Example for Telugu pronouns:
{{
  "nenu": {{"english": "I", "transliteration": "nenu"}},
  "nuvvu": {{"english": "you", "transliteration": "nuvvu"}},
  "atanu": {{"english": "he", "transliteration": "atanu"}}
}}

Example for Spanish pronouns:
{{
  "yo": {{"english": "I", "transliteration": "yo"}},
  "tu": {{"english": "you", "transliteration": "tu"}},
  "el": {{"english": "he", "transliteration": "el"}}
}}

Return ONLY the JSON object starting with {{ and ending with }}. No other text."""
    
    return prompt


def get_total_words(category: str) -> int:
    """
    Get the total number of words in a category.
    
    Args:
        category: The vocabulary category
    
    Returns:
        Total number of words
    """
    words = VOCABULARY_DATA.get(category, [])
    return len(words)


def get_batch_info(category: str, batch_size: int = 25) -> dict:
    """
    Get information about batches needed for a category.
    
    Args:
        category: The vocabulary category
        batch_size: Number of words per batch
    
    Returns:
        Dictionary with batch information
    """
    total_words = get_total_words(category)
    num_batches = (total_words + batch_size - 1) // batch_size  # Ceiling division
    
    return {
        "total_words": total_words,
        "batch_size": batch_size,
        "num_batches": num_batches
    }


def get_functional_skills_prompt(language: str, category: str) -> str:
    """
    Generate a prompt for functional language skills category.
    The response will use the transliteration as the JSON key.
    
    Args:
        language: The target language name
        category: The functional skills category
    
    Returns:
        Formatted prompt string for Hugging Face API
    """
    prompt = f"""Generate {category.lower()} phrases in {language} (transliterated). Return JSON only.

Format - 3 fields:
{{"key1":{{"english":"phrase1","transliteration":"key1","context":"when to use"}}}}

Telugu example:
{{"namaskaram":{{"english":"Hello","transliteration":"namaskaram","context":"Formal greeting"}},"ela unnaru":{{"english":"How are you?","transliteration":"ela unnaru","context":"Asking wellbeing"}}}}

Generate 15-20 common {category} phrases. Return ONLY JSON. Start with {{ end with }}.

Example for Telugu greetings:
{{
  "namaskaram": {{"english": "Hello", "transliteration": "namaskaram", "context": "Formal greeting"}},
  "ela unnaru": {{"english": "How are you?", "transliteration": "ela unnaru", "context": "Asking wellbeing"}},
  "manchiga unnanu": {{"english": "I am fine", "transliteration": "manchiga unnanu", "context": "Response"}},
  "dhanyavadamulu": {{"english": "Thank you", "transliteration": "dhanyavadamulu", "context": "Expressing gratitude"}}
}}

Example for Spanish greetings:
{{
  "hola": {{"english": "Hello", "transliteration": "hola", "context": "General greeting"}},
  "como estas": {{"english": "How are you?", "transliteration": "como estas", "context": "Informal"}},
  "estoy bien": {{"english": "I am fine", "transliteration": "estoy bien", "context": "Response"}},
  "gracias": {{"english": "Thank you", "transliteration": "gracias", "context": "Expressing gratitude"}}
}}

Return ONLY JSON. No other text."""
    
    return prompt