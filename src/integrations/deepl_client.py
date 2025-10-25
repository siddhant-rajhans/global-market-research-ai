"""
DeepL Translation API Integration - Translate content from non-English markets
Used for translating competitor websites, pricing, and features
"""
import os
import asyncio
import aiohttp
from typing import Optional, List, Dict, Any
from pathlib import Path


def load_env():
    """Load environment variables from .env file"""
    env_file = Path(__file__).parent.parent.parent / ".env"
    if env_file.exists():
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()

load_env()


class DeepLClient:
    """
    Client for DeepL Translation API
    Translates competitor content from foreign markets to English
    """
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("DEEPL_API_KEY")
        # DeepL API needs the full URL with /v2 at the end
        base_url = os.getenv("DEEPL_BASE_URL", "https://api-free.deepl.com/v2")
        # Remove trailing slash if present, ensure /v2 is there
        self.base_url = base_url.rstrip('/')
        if not self.base_url.endswith('/v2'):
            self.base_url += '/v2'
        
        if not self.api_key:
            print("[WARNING] No DeepL API key found. Translation will be simulated.")
    
    async def translate(
        self,
        text: str,
        source_lang: Optional[str] = None,
        target_lang: str = "EN"
    ) -> str:
        """
        Translate text to target language
        
        Args:
            text: Text to translate
            source_lang: Source language code (auto-detect if None)
            target_lang: Target language code (default: EN)
        
        Returns:
            Translated text
        """
        if not self.api_key:
            return f"[TRANSLATED] {text}"
        
        async with aiohttp.ClientSession() as session:
            headers = {
                "Authorization": f"DeepL-Auth-Key {self.api_key}",
                "Content-Type": "application/x-www-form-urlencoded"
            }
            
            data = {
                "text": text,
                "target_lang": target_lang
            }
            
            if source_lang:
                data["source_lang"] = source_lang
            
            try:
                async with session.post(
                    f"{self.base_url}/translate",
                    data=data,
                    headers=headers,
                    timeout=30
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        translations = result.get("translations", [])
                        if translations:
                            return translations[0].get("text", text)
                    else:
                        print(f"[DeepL] Error {response.status}: {await response.text()}")
                    
                    return f"[TRANSLATED] {text}"
            except Exception as e:
                print(f"[DeepL] Translation failed: {e}")
                return f"[TRANSLATED] {text}"
    
    async def translate_bulk(
        self,
        texts: List[str],
        source_lang: Optional[str] = None,
        target_lang: str = "EN"
    ) -> List[str]:
        """
        Translate multiple texts at once
        
        Args:
            texts: List of texts to translate
            source_lang: Source language code
            target_lang: Target language code
        
        Returns:
            List of translated texts
        """
        if not self.api_key:
            return [f"[TRANSLATED] {text}" for text in texts]
        
        # DeepL supports bulk translation
        async with aiohttp.ClientSession() as session:
            headers = {
                "Authorization": f"DeepL-Auth-Key {self.api_key}",
                "Content-Type": "application/x-www-form-urlencoded"
            }
            
            # Build form data for multiple texts
            data = {"target_lang": target_lang}
            if source_lang:
                data["source_lang"] = source_lang
            
            # Add each text as separate parameter
            form_data = aiohttp.FormData()
            for key, value in data.items():
                form_data.add_field(key, value)
            for text in texts:
                form_data.add_field("text", text)
            
            try:
                async with session.post(
                    f"{self.base_url}/translate",
                    data=form_data,
                    headers=headers,
                    timeout=30
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        translations = result.get("translations", [])
                        return [t.get("text", texts[i]) for i, t in enumerate(translations)]
                    else:
                        print(f"[DeepL] Bulk translation error: {await response.text()}")
                        return [f"[TRANSLATED] {text}" for text in texts]
            except Exception as e:
                print(f"[DeepL] Bulk translation failed: {e}")
                return [f"[TRANSLATED] {text}" for text in texts]
    
    async def detect_language(self, text: str) -> str:
        """
        Detect the language of text
        
        Args:
            text: Text to analyze
        
        Returns:
            Language code (e.g., "DE", "FR", "JA")
        """
        if not self.api_key:
            return "EN"
        
        # Use translation with auto-detect and check source language
        async with aiohttp.ClientSession() as session:
            headers = {
                "Authorization": f"DeepL-Auth-Key {self.api_key}",
                "Content-Type": "application/x-www-form-urlencoded"
            }
            
            data = {
                "text": text,
                "target_lang": "EN"
            }
            
            try:
                async with session.post(
                    f"{self.base_url}/translate",
                    data=data,
                    headers=headers,
                    timeout=30
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        translations = result.get("translations", [])
                        if translations:
                            return translations[0].get("detected_source_language", "EN")
                    return "EN"
            except Exception as e:
                print(f"[DeepL] Language detection failed: {e}")
                return "EN"
    
    def get_supported_languages(self) -> Dict[str, List[str]]:
        """
        Get list of supported languages
        
        Returns:
            Dict with source and target languages
        """
        return {
            "source": ["DE", "EN", "FR", "ES", "IT", "NL", "PL", "PT", "RU", "JA", "ZH"],
            "target": ["DE", "EN-US", "EN-GB", "FR", "ES", "IT", "NL", "PL", "PT-PT", "PT-BR", "RU", "JA", "ZH"]
        }


# Test function
async def test_deepl():
    """Test DeepL integration"""
    client = DeepLClient()
    
    print("\n=== Testing DeepL Translation API ===\n")
    
    # Test single translation
    print("1. Translating German text...")
    german_text = "Wir sind der führende Anbieter von CRM-Software in Deutschland"
    translated = await client.translate(german_text, source_lang="DE", target_lang="EN")
    print(f"   Original: {german_text}")
    print(f"   Translated: {translated}")
    
    # Test bulk translation
    print("\n2. Translating multiple texts...")
    texts = [
        "Preise ab 29€ pro Monat",
        "Kostenlose Testversion verfügbar",
        "Unbegrenzter Support"
    ]
    translated_texts = await client.translate_bulk(texts, source_lang="DE", target_lang="EN")
    for orig, trans in zip(texts, translated_texts):
        print(f"   {orig} → {trans}")
    
    # Test language detection
    print("\n3. Detecting language...")
    detected = await client.detect_language("Bonjour, comment allez-vous?")
    print(f"   Detected language: {detected}")
    
    # Show supported languages
    print("\n4. Supported languages:")
    languages = client.get_supported_languages()
    print(f"   Source languages: {', '.join(languages['source'][:5])}...")
    print(f"   Target languages: {', '.join(languages['target'][:5])}...")
    
    print("\n=== Test Complete ===\n")


if __name__ == "__main__":
    asyncio.run(test_deepl())
