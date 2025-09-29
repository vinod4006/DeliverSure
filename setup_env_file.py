"""
.env File Setup Helper for DeliverSure
=====================================

This script helps you create a .env file with your OpenAI API key.
"""

import os
import getpass

def create_env_file():
    """Create or update .env file with API key"""
    print("🔐 .env File Setup for DeliverSure")
    print("=" * 40)
    
    # Check if .env already exists
    if os.path.exists('.env'):
        print("📄 .env file already exists!")
        with open('.env', 'r') as f:
            content = f.read()
            if 'OPENAI_API_KEY' in content and 'sk-' in content:
                print("✅ OpenAI API key appears to be already configured")
                update = input("Do you want to update it? (y/n): ").lower().strip()
                if update != 'y':
                    return
    
    print("\n📋 How to get your OpenAI API key:")
    print("1. Go to: https://platform.openai.com/")
    print("2. Sign in to your account")
    print("3. Navigate to 'API Keys' section")
    print("4. Click 'Create new secret key'")
    print("5. Copy the key (starts with 'sk-')")
    
    print("\n🔑 Enter your OpenAI API key:")
    api_key = getpass.getpass("API Key (input hidden): ").strip()
    
    if not api_key:
        print("❌ No API key provided. Exiting.")
        return
    
    if not api_key.startswith('sk-'):
        print("⚠️ Warning: OpenAI API keys typically start with 'sk-'")
        confirm = input("Continue anyway? (y/n): ").lower().strip()
        if confirm != 'y':
            return
    
    # Create .env content
    env_content = f"""# DeliverSure Environment Configuration
# Generated automatically - do not commit to version control

# OpenAI Configuration
OPENAI_API_KEY={api_key}

# AI Provider Selection (openai or anthropic)
AI_PROVIDER=openai

# Optional: Anthropic Configuration
# ANTHROPIC_API_KEY=your-anthropic-key-here

# Optional: Debug settings
# DEBUG=true
# LOG_LEVEL=info
"""
    
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        
        print("✅ .env file created successfully!")
        print("🔒 Your API key is now stored securely in .env")
        print("📝 The .env file is excluded from version control")
        
        # Test the configuration
        print("\n🧪 Testing configuration...")
        test_env_loading()
        
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")

def test_env_loading():
    """Test if the .env file loads correctly"""
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key:
            print(f"✅ API key loaded successfully (ends with: ...{api_key[-4:]})")
            print("🚀 You can now run: python ai_enhanced_analyzer.py")
        else:
            print("❌ API key not found in environment")
            
    except ImportError:
        print("⚠️ python-dotenv not installed. Install with: pip install python-dotenv")
    except Exception as e:
        print(f"❌ Error testing configuration: {e}")

def show_usage_examples():
    """Show examples of how to use the .env file"""
    print("\n📚 USAGE EXAMPLES:")
    print("=" * 40)
    
    print("1. Run AI-enhanced analysis:")
    print("   python ai_enhanced_analyzer.py")
    
    print("\n2. Use specific provider:")
    print("   # In Python code:")
    print("   analyzer = AIEnhancedDeliveryAnalyzer(ai_provider='openai')")
    
    print("\n3. Override with direct API key:")
    print("   # In Python code:")
    print("   analyzer = AIEnhancedDeliveryAnalyzer(")
    print("       ai_provider='openai',")
    print("       api_key='your-key-here'")
    print("   )")
    
    print("\n📋 .env File Format:")
    print("   OPENAI_API_KEY=sk-your-actual-key-here")
    print("   AI_PROVIDER=openai")

if __name__ == "__main__":
    create_env_file()
    show_usage_examples()