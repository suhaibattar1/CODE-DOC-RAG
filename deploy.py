#!/usr/bin/env python3
"""
Deployment script for the Code Documentation RAG System.
This script helps users set up and deploy the application.
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_banner():
    """Print the application banner."""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                    Code Documentation RAG System             ║
    ║                                                              ║
    ║  🚀 Intelligent code documentation with syntax understanding ║
    ║  📚 Multi-language support with AI-powered chat             ║
    ║  🔍 Advanced code analysis and API exploration              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def check_python_version():
    """Check if Python version is compatible."""
    print("🔍 Checking Python version...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def check_dependencies():
    """Check if required dependencies are installed."""
    print("\n🔍 Checking dependencies...")
    
    required_packages = [
        'streamlit', 'langchain', 'chromadb', 'sentence_transformers',
        'PyGithub', 'requests', 'numpy', 'pandas', 'plotly'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} (missing)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        return False
    
    print("✅ All dependencies are installed")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("\n📦 Installing dependencies...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_directories():
    """Create necessary directories."""
    print("\n📁 Creating directories...")
    
    directories = [
        "chroma_db",
        "logs",
        "data"
    ]
    
    for directory in directories:
        try:
            os.makedirs(directory, exist_ok=True)
            print(f"✅ Created directory: {directory}")
        except Exception as e:
            print(f"❌ Failed to create directory {directory}: {e}")
            return False
    
    return True

def run_tests():
    """Run the test suite."""
    print("\n🧪 Running tests...")
    
    try:
        result = subprocess.run([sys.executable, "test_app.py"], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ All tests passed")
            return True
        else:
            print("❌ Some tests failed")
            print("Test output:")
            print(result.stdout)
            print("Test errors:")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Failed to run tests: {e}")
        return False

def start_application():
    """Start the Streamlit application."""
    print("\n🚀 Starting the application...")
    
    try:
        print("📱 The application will open in your default browser")
        print("🌐 If it doesn't open automatically, go to: http://localhost:8501")
        print("\n⏹️  Press Ctrl+C to stop the application")
        
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Failed to start application: {e}")

def setup_environment():
    """Set up environment variables."""
    print("\n⚙️  Setting up environment...")
    
    env_file = Path(".env")
    if not env_file.exists():
        print("📝 Creating .env file...")
        
        env_content = """# GitHub Configuration
# Get your GitHub personal access token from: https://github.com/settings/tokens
GITHUB_TOKEN=your_github_personal_access_token_here

# OpenAI Configuration (optional, for enhanced LLM responses)
# Get your OpenAI API key from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your_openai_api_key_here

# Application Configuration
DEBUG=False
LOG_LEVEL=INFO

# Vector Database Configuration
CHROMA_DB_PATH=./chroma_db
EMBEDDING_MODEL=all-MiniLM-L6-v2

# Processing Configuration
MAX_FILE_SIZE=1048576  # 1MB in bytes
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
"""
        
        try:
            with open(env_file, 'w') as f:
                f.write(env_content)
            print("✅ .env file created")
            print("📝 Please edit .env file with your API keys if needed")
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
    else:
        print("✅ .env file already exists")

def show_usage_instructions():
    """Show usage instructions."""
    print("""
📖 Usage Instructions:

1. 🏠 Home Tab:
   - Overview of the system
   - Quick start guide
   - System status

2. 🔗 Repository Setup:
   - Enter a GitHub repository URL
   - Process and analyze the codebase
   - View repository information

3. 🔍 Code Analysis:
   - Run comprehensive code analysis
   - View complexity metrics
   - Explore detected APIs

4. 💬 Documentation Chat:
   - Ask questions about your code
   - Get contextual explanations
   - View code examples

5. 🔗 API Explorer:
   - Search for functions and classes
   - View function signatures
   - Explore code usage patterns

6. 📊 Analytics:
   - View code statistics
   - Analyze language distribution
   - Monitor system metrics

💡 Tips:
- Use specific questions for better results
- Explore different analysis options
- Check the sidebar for system status
- Use the API explorer to find specific functions
""")

def main():
    """Main deployment function."""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Check dependencies
    if not check_dependencies():
        print("\n📦 Installing missing dependencies...")
        if not install_dependencies():
            return 1
    
    # Create directories
    if not create_directories():
        return 1
    
    # Set up environment
    setup_environment()
    
    # Run tests
    if not run_tests():
        print("\n⚠️  Tests failed, but you can still try running the application")
        response = input("Do you want to continue anyway? (y/n): ")
        if response.lower() != 'y':
            return 1
    
    # Show usage instructions
    show_usage_instructions()
    
    # Start application
    start_application()
    
    return 0

if __name__ == "__main__":
    sys.exit(main()) 