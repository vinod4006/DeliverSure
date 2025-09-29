# Using .env File for API Keys - Complete Guide

## Overview

The DeliverSure system now supports reading API keys from a `.env` file, which is the recommended approach for managing sensitive configuration data.

## Quick Setup

### Step 1: Install Dependencies
```bash
pip install python-dotenv
```

### Step 2: Create .env File
Create a file named `.env` in your project directory:

```bash
# DeliverSure Environment Configuration

# OpenAI Configuration
OPENAI_API_KEY=sk-your-actual-openai-api-key-here

# Optional: Anthropic Configuration
ANTHROPIC_API_KEY=your-anthropic-api-key-here

# AI Provider Selection
AI_PROVIDER=openai
```

### Step 3: Run the System
```bash
python ai_enhanced_analyzer.py
```

The system will automatically:
1. Load the `.env` file using `python-dotenv`
2. Read your API key from the environment variables
3. Initialize the AI client with your key

## Automated Setup

### Option 1: Interactive Setup Script
```bash
python setup_env_file.py
```

This script will:
- Guide you through getting an OpenAI API key
- Create the `.env` file automatically
- Test the configuration
- Show usage examples

### Option 2: Manual .env Creation
1. Copy the example file:
   ```bash
   copy .env.example .env
   ```
2. Edit `.env` and replace `sk-your-openai-api-key-here` with your actual key

## How It Works

### Code Implementation
The system uses this priority order for API keys:

```python
def __init__(self, data_path="data", ai_provider="openai", api_key=None):
    # 1. Direct parameter (highest priority)
    if api_key:
        self.api_key = api_key
    else:
        # 2. Environment variables from .env file
        if ai_provider == "openai":
            self.api_key = os.getenv('OPENAI_API_KEY')
        elif ai_provider == "anthropic":
            self.api_key = os.getenv('ANTHROPIC_API_KEY')
```

### Automatic .env Loading
```python
from dotenv import load_dotenv
load_dotenv()  # Loads .env file automatically at startup
```

## Usage Examples

### Basic Usage (uses .env file)
```python
from ai_enhanced_analyzer import AIEnhancedDeliveryAnalyzer

# Automatically reads from .env file
analyzer = AIEnhancedDeliveryAnalyzer()
analyzer.demo_ai_capabilities()
```

### Specify Provider (uses .env file)
```python
# Uses OPENAI_API_KEY from .env
analyzer = AIEnhancedDeliveryAnalyzer(ai_provider="openai")

# Uses ANTHROPIC_API_KEY from .env  
analyzer = AIEnhancedDeliveryAnalyzer(ai_provider="anthropic")
```

### Override with Direct Key
```python
# Bypasses .env file and uses direct key
analyzer = AIEnhancedDeliveryAnalyzer(
    ai_provider="openai",
    api_key="sk-your-key-here"
)
```

## Security Features

### File Protection
- `.env` file is automatically excluded from version control via `.gitignore`
- Contains sensitive data that should never be committed to Git
- Uses local file system permissions for security

### Best Practices Implemented
```bash
# .gitignore includes:
.env
*.pyc
__pycache__/
```

### Example .env Structure
```bash
# Good - specific and organized
OPENAI_API_KEY=sk-1234567890abcdef...
ANTHROPIC_API_KEY=ant-api03-5678...
AI_PROVIDER=openai
DEBUG=false

# Bad - don't include comments with actual keys
# OPENAI_API_KEY=sk-real-key-here  # This is my key
```

## Troubleshooting

### Problem: "AI client not available"
**Solution**: Check your .env file:
```bash
# Verify .env file exists
ls -la .env

# Check content (without showing actual key)
cat .env | grep "OPENAI_API_KEY=" | head -c 20
```

### Problem: "Module not found: dotenv"
**Solution**: Install python-dotenv:
```bash
pip install python-dotenv
```

### Problem: API key not working
**Solution**: Verify key format:
```bash
# OpenAI keys should start with 'sk-'
# Anthropic keys should start with 'ant-api'
```

## Testing Your Setup

### Quick Test Script
```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

if api_key:
    print(f"✅ API key loaded: ...{api_key[-4:]}")
else:
    print("❌ No API key found")
```

### Full System Test
```bash
python ai_enhanced_analyzer.py
```

Look for:
```
✓ OpenAI client initialized  # Success
```

Instead of:
```
⚠️ AI client not available   # Needs configuration
```

## Advanced Configuration

### Multiple Providers
```bash
# .env file with both providers
OPENAI_API_KEY=sk-openai-key-here
ANTHROPIC_API_KEY=ant-anthropic-key-here
AI_PROVIDER=openai
```

### Environment-Specific Configuration
```bash
# Development .env
DEBUG=true
LOG_LEVEL=debug
OPENAI_API_KEY=sk-dev-key

# Production .env  
DEBUG=false
LOG_LEVEL=error
OPENAI_API_KEY=sk-prod-key
```

### Custom Configuration Loading
```python
from dotenv import load_dotenv

# Load from specific file
load_dotenv('.env.production')

# Load with override
load_dotenv(override=True)
```

## File Structure

```
DeliverSure/
├── .env                    # Your API keys (created by you)
├── .env.example           # Template file (in repository)
├── .gitignore             # Excludes .env from Git
├── setup_env_file.py      # Interactive setup helper
├── ai_enhanced_analyzer.py # Main program (reads .env automatically)
└── ...
```

## Migration from Other Methods

### From Environment Variables
If you were using `$env:OPENAI_API_KEY = "..."`, you can:
1. Create `.env` file with `OPENAI_API_KEY=...`
2. Remove the PowerShell environment variable
3. The system will automatically use the .env file

### From Hardcoded Keys
If you had keys in code:
1. Remove the hardcoded key from source code
2. Add the key to `.env` file
3. The system will automatically load it

## Benefits of .env Approach

### Security
- ✅ Keys never appear in source code
- ✅ Excluded from version control automatically  
- ✅ Easy to rotate keys without code changes

### Convenience  
- ✅ No need to set environment variables manually
- ✅ Works across different terminals and sessions
- ✅ Easy to share configuration templates

### Flexibility
- ✅ Support multiple environments (dev, staging, prod)
- ✅ Easy to switch between different API providers
- ✅ Can override with direct parameters when needed

This approach follows industry best practices for managing API keys and sensitive configuration data.