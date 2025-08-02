#!/usr/bin/env python3
"""
Test script for the Code Documentation RAG System.
This script tests the basic functionality of the system components.
"""

import sys
import os
import traceback

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test if all modules can be imported successfully."""
    print("🔍 Testing module imports...")
    
    try:
        from github_processor import GitHubProcessor
        print("✅ GitHubProcessor imported successfully")
    except Exception as e:
        print(f"❌ Failed to import GitHubProcessor: {e}")
        return False
    
    try:
        from rag_system import RAGSystem
        print("✅ RAGSystem imported successfully")
    except Exception as e:
        print(f"❌ Failed to import RAGSystem: {e}")
        return False
    
    try:
        from code_analyzer import CodeAnalyzer
        print("✅ CodeAnalyzer imported successfully")
    except Exception as e:
        print(f"❌ Failed to import CodeAnalyzer: {e}")
        return False
    
    try:
        from ui_components import create_header, create_sidebar
        print("✅ UI components imported successfully")
    except Exception as e:
        print(f"❌ Failed to import UI components: {e}")
        return False
    
    return True

def test_config():
    """Test configuration loading."""
    print("\n🔍 Testing configuration...")
    
    try:
        from config import Config
        print("✅ Config imported successfully")
        
        # Test configuration validation
        if Config.validate():
            print("✅ Configuration validation passed")
        else:
            print("❌ Configuration validation failed")
            return False
        
        # Test language detection
        test_languages = ['.py', '.js', '.java', '.cpp', '.unknown']
        for ext in test_languages:
            language = Config.get_language(ext)
            print(f"   {ext} -> {language}")
        
        return True
        
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

def test_github_processor():
    """Test GitHub processor functionality."""
    print("\n🔍 Testing GitHub processor...")
    
    try:
        from github_processor import GitHubProcessor
        
        # Create processor instance
        processor = GitHubProcessor()
        print("✅ GitHubProcessor instance created")
        
        # Test URL parsing
        test_urls = [
            "https://github.com/username/repo",
            "git@github.com:username/repo.git",
            "invalid-url"
        ]
        
        for url in test_urls:
            result = processor._parse_repo_url(url)
            if result:
                print(f"✅ URL parsed: {url} -> {result}")
            else:
                print(f"❌ URL parsing failed: {url}")
        
        return True
        
    except Exception as e:
        print(f"❌ GitHub processor test failed: {e}")
        traceback.print_exc()
        return False

def test_code_analyzer():
    """Test code analyzer functionality."""
    print("\n🔍 Testing code analyzer...")
    
    try:
        from code_analyzer import CodeAnalyzer
        
        # Create analyzer instance
        analyzer = CodeAnalyzer()
        print("✅ CodeAnalyzer instance created")
        
        # Test language detection
        test_code = """
def hello_world():
    print("Hello, World!")
    return True
"""
        
        # Test complexity calculation
        complexity = analyzer._calculate_python_complexity(test_code)
        print(f"✅ Python complexity calculation: {complexity}")
        
        return True
        
    except Exception as e:
        print(f"❌ Code analyzer test failed: {e}")
        traceback.print_exc()
        return False

def test_rag_system():
    """Test RAG system functionality."""
    print("\n🔍 Testing RAG system...")
    
    try:
        from rag_system import RAGSystem
        
        # Create RAG system instance
        rag = RAGSystem()
        print("✅ RAGSystem instance created")
        
        # Test text splitting
        test_text = "This is a test document. It contains multiple sentences. We will test the text splitting functionality."
        chunks = rag.text_splitter.split_text(test_text)
        print(f"✅ Text splitting: {len(chunks)} chunks created")
        
        return True
        
    except Exception as e:
        print(f"❌ RAG system test failed: {e}")
        traceback.print_exc()
        return False

def test_dependencies():
    """Test if all required dependencies are available."""
    print("\n🔍 Testing dependencies...")
    
    required_packages = [
        'streamlit',
        'langchain',
        'chromadb',
        'sentence_transformers',
        'PyGithub',
        'requests',
        'numpy',
        'pandas',
        'plotly'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} available")
        except ImportError:
            print(f"❌ {package} missing")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Please install missing packages using: pip install -r requirements.txt")
        return False
    
    return True

def main():
    """Run all tests."""
    print("🚀 Starting Code Documentation RAG System Tests\n")
    
    tests = [
        ("Dependencies", test_dependencies),
        ("Configuration", test_config),
        ("Module Imports", test_imports),
        ("GitHub Processor", test_github_processor),
        ("Code Analyzer", test_code_analyzer),
        ("RAG System", test_rag_system),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'='*50}")
        print(f"Running {test_name} Test")
        print('='*50)
        
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} test PASSED")
            else:
                print(f"❌ {test_name} test FAILED")
        except Exception as e:
            print(f"❌ {test_name} test FAILED with exception: {e}")
            traceback.print_exc()
    
    print(f"\n{'='*50}")
    print(f"Test Results: {passed}/{total} tests passed")
    print('='*50)
    
    if passed == total:
        print("🎉 All tests passed! The system is ready to use.")
        print("\nTo run the application:")
        print("  streamlit run app.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main()) 