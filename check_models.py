# Check Available Gemini Models
# Run this to see which models work with your API key

import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key
load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')

if not api_key:
    print("❌ No API key found!")
    exit()

# Configure Gemini
genai.configure(api_key=api_key)

print("🔍 Checking available models...\n")
print("=" * 60)

# List all available models
try:
    models = genai.list_models()
    print("✅ Available models:\n")
    
    for model in models:
        # Check if model supports generateContent
        if 'generateContent' in model.supported_generation_methods:
            print(f"✓ {model.name}")
            print(f"  Description: {model.display_name}")
            print()
    
    print("=" * 60)
    print("\n💡 Copy one of the model names above and use it in your agent!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\n🔧 Your API key might be invalid or expired.")
    print("   Get a new one at: https://makersuite.google.com/app/apikey")
