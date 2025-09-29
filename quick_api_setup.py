"""
Quick OpenAI API Key Setup Example
==================================

Follow these steps to configure your OpenAI API key for DeliverSure:
"""

# Method 1: Set Environment Variable in PowerShell (Recommended)
print("""
METHOD 1: Environment Variable (PowerShell)
===========================================

1. Open PowerShell and run:
   $env:OPENAI_API_KEY = "sk-your-actual-api-key-here"

2. Verify it's set:
   echo $env:OPENAI_API_KEY

3. Run the AI analyzer:
   python ai_enhanced_analyzer.py
""")

# Method 2: Direct in Python Code
print("""
METHOD 2: Direct in Python Code
===============================

Edit ai_enhanced_analyzer.py and change the last lines to:

if __name__ == "__main__":
    # Replace with your actual API key
    analyzer = AIEnhancedDeliveryAnalyzer(
        ai_provider="openai",
        api_key="sk-your-actual-api-key-here"
    )
    analyzer.demo_ai_capabilities()
""")

# Method 3: Create .env file
print("""
METHOD 3: Create .env File
=========================

1. Create a file named '.env' in this directory
2. Add this line to the file:
   OPENAI_API_KEY=sk-your-actual-api-key-here
3. Install python-dotenv:
   pip install python-dotenv
4. The system will automatically load the key
""")

print("""
HOW TO GET OPENAI API KEY:
=========================

1. Go to: https://platform.openai.com/
2. Sign up or log in
3. Click on your profile → "View API keys"
4. Click "Create new secret key"
5. Copy the key (starts with "sk-")
6. Use one of the methods above to configure it

IMPORTANT: Keep your API key secure and never commit it to version control!
""")

# Test current configuration
import os

current_key = os.getenv('OPENAI_API_KEY')
if current_key:
    print(f"✅ Current API key configured: ...{current_key[-4:]}")
else:
    print("❌ No API key found in environment variables")
    print("Please use one of the methods above to configure your key.")