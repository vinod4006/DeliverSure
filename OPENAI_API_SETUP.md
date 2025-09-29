# OpenAI API Key Configuration Guide

## Method 1: Environment Variable (Most Secure)

### Windows PowerShell:
```powershell
# Set for current session
$env:OPENAI_API_KEY = "your-actual-api-key-here"

# Set permanently for your user
[Environment]::SetEnvironmentVariable("OPENAI_API_KEY", "your-actual-api-key-here", "User")

# Verify it's set
echo $env:OPENAI_API_KEY
```

### Windows Command Prompt:
```cmd
# Set for current session
set OPENAI_API_KEY=your-actual-api-key-here

# Set permanently
setx OPENAI_API_KEY "your-actual-api-key-here"
```

### Then run the analyzer:
```powershell
python ai_enhanced_analyzer.py
```

## Method 2: Direct Parameter (Quick Testing)

### Modified initialization:
```python
# In your Python script
analyzer = AIEnhancedDeliveryAnalyzer(
    ai_provider="openai", 
    api_key="your-actual-api-key-here"
)
```

## Method 3: Configuration File (Organized Approach)

### Create a config.json file:
```json
{
    "openai_api_key": "your-actual-api-key-here",
    "anthropic_api_key": "your-anthropic-key-here",
    "ai_provider": "openai"
}
```

### Load from config:
```python
import json

with open('config.json', 'r') as f:
    config = json.load(f)

analyzer = AIEnhancedDeliveryAnalyzer(
    ai_provider=config["ai_provider"],
    api_key=config["openai_api_key"]
)
```

## Method 4: .env File (Professional Approach)

### Install python-dotenv:
```bash
pip install python-dotenv
```

### Create .env file:
```
OPENAI_API_KEY=your-actual-api-key-here
ANTHROPIC_API_KEY=your-anthropic-key-here
AI_PROVIDER=openai
```

### Load in Python:
```python
from dotenv import load_dotenv
import os

load_dotenv()

analyzer = AIEnhancedDeliveryAnalyzer(
    ai_provider=os.getenv("AI_PROVIDER", "openai"),
    api_key=os.getenv("OPENAI_API_KEY")
)
```

## How to Get OpenAI API Key

1. Go to https://platform.openai.com/
2. Sign up or log in to your account
3. Navigate to "API Keys" section
4. Click "Create new secret key"
5. Copy the key (it starts with "sk-...")
6. Store it securely using one of the methods above

## Security Best Practices

❌ **DON'T:**
- Hardcode API keys in source code
- Commit API keys to version control
- Share API keys in plain text

✅ **DO:**
- Use environment variables
- Use .env files (add to .gitignore)
- Rotate keys regularly
- Monitor API usage

## Testing Your Setup

```python
# Test script to verify API key works
from ai_enhanced_analyzer import AIEnhancedDeliveryAnalyzer

try:
    analyzer = AIEnhancedDeliveryAnalyzer(ai_provider="openai")
    print("✅ OpenAI API key configured successfully!")
except Exception as e:
    print(f"❌ Error: {e}")
```