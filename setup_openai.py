"""
OpenAI API Key Setup Helper
===========================

This script helps you securely configure your OpenAI API key for DeliverSure.
"""

import os
import sys
import getpass

def setup_openai_key():
    """Interactive setup for OpenAI API key"""
    print("🔑 OpenAI API Key Setup for DeliverSure")
    print("=" * 50)
    
    # Check if key already exists
    existing_key = os.getenv('OPENAI_API_KEY')
    if existing_key:
        print(f"✅ OpenAI API key already configured (ends with: ...{existing_key[-4:]})")
        update = input("Do you want to update it? (y/n): ").lower().strip()
        if update != 'y':
            print("Keeping existing key.")
            return existing_key
    
    print("\n📋 To get your OpenAI API key:")
    print("1. Go to https://platform.openai.com/")
    print("2. Sign up or log in")
    print("3. Navigate to 'API Keys' section")
    print("4. Click 'Create new secret key'")
    print("5. Copy the key (starts with 'sk-')")
    
    # Get API key from user
    print("\n🔐 Enter your OpenAI API key:")
    api_key = getpass.getpass("API Key (input hidden): ").strip()
    
    if not api_key:
        print("❌ No API key provided. Exiting.")
        return None
    
    if not api_key.startswith('sk-'):
        print("⚠️ Warning: OpenAI API keys typically start with 'sk-'")
        confirm = input("Continue anyway? (y/n): ").lower().strip()
        if confirm != 'y':
            return None
    
    # Choose storage method
    print("\n📁 How would you like to store the API key?")
    print("1. Environment variable (recommended)")
    print("2. .env file (good for development)")
    print("3. Just for this session")
    
    choice = input("Enter choice (1-3): ").strip()
    
    if choice == "1":
        set_environment_variable(api_key)
    elif choice == "2":
        create_env_file(api_key)
    elif choice == "3":
        os.environ['OPENAI_API_KEY'] = api_key
        print("✅ API key set for this session only")
    else:
        print("❌ Invalid choice. Setting for session only.")
        os.environ['OPENAI_API_KEY'] = api_key
    
    return api_key

def set_environment_variable(api_key):
    """Set permanent environment variable"""
    try:
        if sys.platform == "win32":
            # Windows
            import winreg
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment', 0, winreg.KEY_ALL_ACCESS)
            winreg.SetValueEx(key, 'OPENAI_API_KEY', 0, winreg.REG_SZ, api_key)
            winreg.CloseKey(key)
            
            # Also set for current session
            os.environ['OPENAI_API_KEY'] = api_key
            
            print("✅ API key set as permanent environment variable")
            print("⚠️ You may need to restart your terminal/IDE to see the change")
        else:
            # Unix/Linux/Mac
            shell_config = os.path.expanduser("~/.bashrc")
            if os.path.exists(os.path.expanduser("~/.zshrc")):
                shell_config = os.path.expanduser("~/.zshrc")
            
            with open(shell_config, "a") as f:
                f.write(f'\nexport OPENAI_API_KEY="{api_key}"\n')
            
            # Also set for current session
            os.environ['OPENAI_API_KEY'] = api_key
            
            print(f"✅ API key added to {shell_config}")
            print("⚠️ Run 'source ~/.bashrc' or restart terminal to apply")
            
    except Exception as e:
        print(f"❌ Failed to set environment variable: {e}")
        print("Setting for current session only...")
        os.environ['OPENAI_API_KEY'] = api_key

def create_env_file(api_key):
    """Create .env file"""
    try:
        env_content = f"OPENAI_API_KEY={api_key}\n"
        
        # Check if .env already exists
        if os.path.exists('.env'):
            with open('.env', 'r') as f:
                existing_content = f.read()
            
            if 'OPENAI_API_KEY' in existing_content:
                # Update existing key
                lines = existing_content.split('\n')
                lines = [line for line in lines if not line.startswith('OPENAI_API_KEY')]
                env_content = '\n'.join(lines) + f'\nOPENAI_API_KEY={api_key}\n'
            else:
                # Append to existing file
                env_content = existing_content + f'\nOPENAI_API_KEY={api_key}\n'
        
        with open('.env', 'w') as f:
            f.write(env_content)
        
        # Also set for current session
        os.environ['OPENAI_API_KEY'] = api_key
        
        print("✅ API key saved to .env file")
        print("💡 Remember to add .env to your .gitignore file!")
        
        # Create .gitignore if it doesn't exist
        if not os.path.exists('.gitignore'):
            with open('.gitignore', 'w') as f:
                f.write('.env\n*.pyc\n__pycache__/\n')
            print("✅ Created .gitignore file with .env entry")
        
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        print("Setting for current session only...")
        os.environ['OPENAI_API_KEY'] = api_key

def test_api_connection():
    """Test if the API key works"""
    print("\n🧪 Testing API connection...")
    
    try:
        from ai_enhanced_analyzer import AIEnhancedDeliveryAnalyzer
        
        # Try to initialize with AI
        analyzer = AIEnhancedDeliveryAnalyzer(ai_provider="openai")
        
        if analyzer.ai_client:
            print("✅ OpenAI API key is working!")
            print("🚀 You can now run: python ai_enhanced_analyzer.py")
        else:
            print("⚠️ API key set but AI client not initialized")
            print("This might be due to missing dependencies")
            print("Try: pip install openai")
            
    except ImportError as e:
        print("⚠️ Missing dependencies. Install with:")
        print("pip install openai pandas numpy")
    except Exception as e:
        print(f"❌ API test failed: {e}")
        print("Please check your API key and internet connection")

def main():
    """Main setup function"""
    api_key = setup_openai_key()
    
    if api_key:
        test_api_connection()
        
        print("\n🎉 Setup complete!")
        print("\nNext steps:")
        print("1. Run: python ai_enhanced_analyzer.py")
        print("2. Or try the demo: python demo_script.py")
        print("3. Check the AI Integration Guide: AI_Integration_Guide.md")
    else:
        print("❌ Setup cancelled")

if __name__ == "__main__":
    main()