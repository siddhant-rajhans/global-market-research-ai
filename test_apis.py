"""
Test all API integrations to verify they work
"""
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from integrations.google_search_client import GoogleSearchClient
from integrations.manus_client import ManusClient
from integrations.deepl_client import DeepLClient


async def test_all_apis():
    """Test all three API integrations"""
    
    print("\n" + "="*70)
    print("API INTEGRATION TEST")
    print("="*70 + "\n")
    
    # Test 1: Google Search
    print("1️⃣  Testing Google Search API...")
    try:
        google = GoogleSearchClient()
        if google.api_key and google.cx:
            results = await google.search_competitors("CRM software", "Germany", max_results=3)
            if results and results[0].get('source') != 'mock':
                print("   ✅ Google Search: WORKING")
                print(f"   Found: {results[0]['name']}")
            else:
                print("   ⚠️  Google Search: Using mock data (check CX ID)")
        else:
            print("   ❌ Google Search: Missing API key or CX ID")
    except Exception as e:
        print(f"   ❌ Google Search: Error - {e}")
    
    # Test 2: Manus
    print("\n2️⃣  Testing Manus API...")
    try:
        manus = ManusClient()
        if manus.api_key:
            pricing = await manus.extract_pricing("https://example.com")
            if pricing and 'plans' in pricing:
                print("   ✅ Manus: WORKING")
                print(f"   Extracted: {len(pricing['plans'])} pricing plans")
            else:
                print("   ⚠️  Manus: Connected but no data")
        else:
            print("   ❌ Manus: Missing API key")
    except Exception as e:
        print(f"   ❌ Manus: Error - {e}")
    
    # Test 3: DeepL
    print("\n3️⃣  Testing DeepL API...")
    try:
        deepl = DeepLClient()
        if deepl.api_key:
            test_text = "Hallo Welt"
            result = await deepl.translate(test_text, source_lang="DE", target_lang="EN")
            if result and not result.startswith("[TRANSLATED]"):
                print("   ✅ DeepL: WORKING")
                print(f"   '{test_text}' → '{result}'")
            else:
                print("   ⚠️  DeepL: Using mock translation (check API key)")
        else:
            print("   ❌ DeepL: Missing API key")
    except Exception as e:
        print(f"   ❌ DeepL: Error - {e}")
    
    print("\n" + "="*70)
    print("TEST COMPLETE")
    print("="*70 + "\n")
    
    print("📝 Next Steps:")
    print("   1. If Google Search shows 'mock data', create Custom Search Engine")
    print("   2. If DeepL shows 'mock translation', verify API key is valid")
    print("   3. If Manus shows error, verify API key format")
    print("\n   All services fall back to mock data if APIs don't work")
    print("   So your demo will ALWAYS work! ✨\n")


if __name__ == "__main__":
    asyncio.run(test_all_apis())
