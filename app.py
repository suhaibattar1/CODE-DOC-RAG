import streamlit as st
import os
from dotenv import load_dotenv
from streamlit_ace import st_ace
from streamlit_option_menu import option_menu
import plotly.express as px
import pandas as pd
from datetime import datetime

# Import our custom modules
from src.github_processor import GitHubProcessor
from src.rag_system import RAGSystem
from src.code_analyzer import CodeAnalyzer
from src.ui_components import create_sidebar, create_header, create_footer

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Code Documentation RAG",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
    }
    .code-block {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #e9ecef;
        font-family: 'Courier New', monospace;
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #5a6fd8 0%, #6a4190 100%);
        transform: translateY(-2px);
        transition: all 0.3s ease;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Initialize session state
    if 'rag_system' not in st.session_state:
        st.session_state.rag_system = None
    if 'github_processor' not in st.session_state:
        st.session_state.github_processor = None
    if 'code_analyzer' not in st.session_state:
        st.session_state.code_analyzer = None
    if 'repository_data' not in st.session_state:
        st.session_state.repository_data = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []

    # Create header
    create_header()
    
    # Create sidebar
    selected = create_sidebar()
    
    # Main content area
    if selected == "Home":
        show_home_page()
    elif selected == "Repository Setup":
        show_repository_setup()
    elif selected == "Code Analysis":
        show_code_analysis()
    elif selected == "Documentation Chat":
        show_documentation_chat()
    elif selected == "API Explorer":
        show_api_explorer()
    elif selected == "Analytics":
        show_analytics()
    
    # Create footer
    create_footer()

def show_home_page():
    """Display the home page with overview and quick start guide."""
    st.markdown("""
    <div class="main-header">
        <h1>🚀 Code Documentation RAG System</h1>
        <p>Intelligent code documentation with syntax understanding and contextual explanations</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Features overview
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>📚 Multi-Language Support</h3>
            <p>Process code from Python, JavaScript, Java, C++, and more with syntax-aware parsing</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>🔍 Intelligent Search</h3>
            <p>Semantic search across codebases with context-aware retrieval and explanations</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>💡 Code Examples</h3>
            <p>Generate contextual code examples and implementation details based on your queries</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Quick start guide
    st.markdown("## 🚀 Quick Start Guide")
    
    st.markdown("""
    1. **Repository Setup**: Go to the Repository Setup tab and enter a GitHub repository URL
    2. **Code Analysis**: Let the system analyze and index your codebase
    3. **Start Chatting**: Use the Documentation Chat to ask questions about your code
    4. **Explore APIs**: Use the API Explorer to understand function signatures and usage
    """)
    
    # System status
    st.markdown("## 📊 System Status")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        status = "✅ Ready" if st.session_state.rag_system else "❌ Not Initialized"
        st.metric("RAG System", status)
    
    with col2:
        status = "✅ Connected" if st.session_state.github_processor else "❌ Not Connected"
        st.metric("GitHub Connection", status)
    
    with col3:
        files_count = len(st.session_state.repository_data.get('files', [])) if st.session_state.repository_data else 0
        st.metric("Files Processed", files_count)
    
    with col4:
        chat_count = len(st.session_state.chat_history)
        st.metric("Chat Sessions", chat_count)

def show_repository_setup():
    """Display the repository setup interface."""
    st.markdown("## 🔗 Repository Setup")
    
    # GitHub repository input
    repo_url = st.text_input(
        "GitHub Repository URL",
        placeholder="https://github.com/username/repository",
        help="Enter the full GitHub repository URL"
    )
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        if st.button("🔍 Process Repository", type="primary"):
            if repo_url:
                process_repository(repo_url)
            else:
                st.error("Please enter a valid GitHub repository URL")
    
    with col2:
        if st.session_state.repository_data:
            st.success(f"✅ Repository processed successfully!")
            st.info(f"Found {len(st.session_state.repository_data.get('files', []))} files")
    
    # Repository information display
    if st.session_state.repository_data:
        st.markdown("### 📋 Repository Information")
        
        repo_info = st.session_state.repository_data.get('info', {})
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write(f"**Name:** {repo_info.get('name', 'N/A')}")
            st.write(f"**Owner:** {repo_info.get('owner', 'N/A')}")
            st.write(f"**Language:** {repo_info.get('language', 'N/A')}")
        
        with col2:
            st.write(f"**Stars:** {repo_info.get('stargazers_count', 'N/A')}")
            st.write(f"**Forks:** {repo_info.get('forks_count', 'N/A')}")
            st.write(f"**Last Updated:** {repo_info.get('updated_at', 'N/A')}")
        
        # File statistics
        st.markdown("### 📊 File Statistics")
        
        files = st.session_state.repository_data.get('files', [])
        if files:
            file_extensions = {}
            for file in files:
                ext = file.get('extension', 'unknown')
                file_extensions[ext] = file_extensions.get(ext, 0) + 1
            
            # Create pie chart
            if file_extensions:
                df = pd.DataFrame(list(file_extensions.items()), columns=['Extension', 'Count'])
                fig = px.pie(df, values='Count', names='Extension', title='File Types Distribution')
                st.plotly_chart(fig, use_container_width=True)

def show_code_analysis():
    """Display the code analysis interface."""
    st.markdown("## 🔍 Code Analysis")
    
    if not st.session_state.repository_data:
        st.warning("Please set up a repository first in the Repository Setup tab.")
        return
    
    # Analysis options
    st.markdown("### ⚙️ Analysis Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        analyze_syntax = st.checkbox("Syntax Analysis", value=True)
        analyze_apis = st.checkbox("API Detection", value=True)
        analyze_dependencies = st.checkbox("Dependency Analysis", value=True)
    
    with col2:
        analyze_complexity = st.checkbox("Code Complexity", value=True)
        analyze_patterns = st.checkbox("Design Patterns", value=True)
        generate_docs = st.checkbox("Generate Documentation", value=True)
    
    if st.button("🔍 Start Analysis", type="primary"):
        with st.spinner("Analyzing code..."):
            perform_code_analysis()
    
    # Display analysis results
    if 'analysis_results' in st.session_state:
        st.markdown("### 📈 Analysis Results")
        
        results = st.session_state.analysis_results
        
        # Code complexity metrics
        if 'complexity' in results:
            st.markdown("#### Code Complexity")
            complexity_data = results['complexity']
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Average Complexity", f"{complexity_data.get('avg_complexity', 0):.2f}")
            with col2:
                st.metric("Max Complexity", complexity_data.get('max_complexity', 0))
            with col3:
                st.metric("Files Analyzed", complexity_data.get('files_analyzed', 0))
        
        # API detection results
        if 'apis' in results:
            st.markdown("#### API Detection")
            apis = results['apis']
            
            if apis:
                for api in apis[:10]:  # Show first 10 APIs
                    with st.expander(f"🔗 {api.get('name', 'Unknown')}"):
                        st.write(f"**Type:** {api.get('type', 'N/A')}")
                        st.write(f"**File:** {api.get('file', 'N/A')}")
                        st.write(f"**Line:** {api.get('line', 'N/A')}")
                        if api.get('description'):
                            st.write(f"**Description:** {api['description']}")

def show_documentation_chat():
    """Display the documentation chat interface."""
    st.markdown("## 💬 Documentation Chat")
    
    if not st.session_state.rag_system:
        st.warning("Please set up a repository and initialize the RAG system first.")
        return
    
    # Chat interface
    st.markdown("### 🤖 Ask Questions About Your Code")
    
    # Chat history
    if st.session_state.chat_history:
        st.markdown("#### 📝 Chat History")
        for i, (user_msg, bot_msg) in enumerate(st.session_state.chat_history):
            with st.expander(f"Q: {user_msg[:50]}..."):
                st.write(f"**You:** {user_msg}")
                st.write(f"**Assistant:** {bot_msg}")
    
    # New message input
    user_question = st.text_area(
        "Ask a question about your code:",
        placeholder="e.g., How does the authentication system work?",
        height=100
    )
    
    col1, col2 = st.columns([1, 4])
    
    with col1:
        if st.button("💬 Send", type="primary"):
            if user_question:
                get_chat_response(user_question)
            else:
                st.error("Please enter a question.")
    
    with col2:
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_history = []
            st.rerun()

def show_api_explorer():
    """Display the API explorer interface."""
    st.markdown("## 🔍 API Explorer")
    
    if not st.session_state.repository_data:
        st.warning("Please set up a repository first in the Repository Setup tab.")
        return
    
    # API search
    st.markdown("### 🔎 Search APIs")
    
    search_term = st.text_input(
        "Search for APIs:",
        placeholder="e.g., authentication, database, api",
        help="Search for functions, classes, or methods in your codebase"
    )
    
    if st.button("🔍 Search", type="primary"):
        if search_term:
            search_apis(search_term)
        else:
            st.error("Please enter a search term.")
    
    # Display API results
    if 'api_search_results' in st.session_state:
        st.markdown("### 📋 API Results")
        
        results = st.session_state.api_search_results
        
        for api in results:
            with st.expander(f"🔗 {api.get('name', 'Unknown')}"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**Type:** {api.get('type', 'N/A')}")
                    st.write(f"**File:** {api.get('file', 'N/A')}")
                    st.write(f"**Line:** {api.get('line', 'N/A')}")
                
                with col2:
                    st.write(f"**Parameters:** {api.get('parameters', 'N/A')}")
                    st.write(f"**Return Type:** {api.get('return_type', 'N/A')}")
                
                if api.get('description'):
                    st.write(f"**Description:** {api['description']}")
                
                if api.get('code_snippet'):
                    st.markdown("**Code Snippet:**")
                    st.code(api['code_snippet'], language=api.get('language', 'python'))

def show_analytics():
    """Display analytics and metrics."""
    st.markdown("## 📊 Analytics Dashboard")
    
    if not st.session_state.repository_data:
        st.warning("Please set up a repository first in the Repository Setup tab.")
        return
    
    # Repository metrics
    st.markdown("### 📈 Repository Metrics")
    
    files = st.session_state.repository_data.get('files', [])
    
    if files:
        # File size distribution
        file_sizes = [file.get('size', 0) for file in files]
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total Files", len(files))
            st.metric("Total Size (KB)", sum(file_sizes) // 1024)
            st.metric("Average File Size (KB)", sum(file_sizes) // len(files) // 1024)
        
        with col2:
            # File size histogram
            df_sizes = pd.DataFrame(file_sizes, columns=['Size (bytes)'])
            fig = px.histogram(df_sizes, x='Size (bytes)', title='File Size Distribution')
            st.plotly_chart(fig, use_container_width=True)
    
    # Chat analytics
    if st.session_state.chat_history:
        st.markdown("### 💬 Chat Analytics")
        
        chat_df = pd.DataFrame([
            {
                'timestamp': datetime.now(),
                'question_length': len(user_msg),
                'response_length': len(bot_msg)
            }
            for user_msg, bot_msg in st.session_state.chat_history
        ])
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total Questions", len(st.session_state.chat_history))
            st.metric("Average Question Length", chat_df['question_length'].mean())
        
        with col2:
            st.metric("Average Response Length", chat_df['response_length'].mean())
            
            # Question length distribution
            fig = px.histogram(chat_df, x='question_length', title='Question Length Distribution')
            st.plotly_chart(fig, use_container_width=True)

def process_repository(repo_url):
    """Process a GitHub repository."""
    try:
        with st.spinner("Processing repository..."):
            # Initialize GitHub processor
            st.session_state.github_processor = GitHubProcessor()
            
            # Process the repository
            repo_data = st.session_state.github_processor.process_repository(repo_url)
            st.session_state.repository_data = repo_data
            
            # Initialize RAG system
            st.session_state.rag_system = RAGSystem()
            st.session_state.rag_system.initialize(repo_data)
            
            # Initialize code analyzer
            st.session_state.code_analyzer = CodeAnalyzer()
            
            st.success("Repository processed successfully!")
            
    except Exception as e:
        st.error(f"Error processing repository: {str(e)}")

def perform_code_analysis():
    """Perform code analysis on the repository."""
    try:
        with st.spinner("Performing code analysis..."):
            results = st.session_state.code_analyzer.analyze_repository(
                st.session_state.repository_data
            )
            st.session_state.analysis_results = results
            st.success("Code analysis completed!")
            
    except Exception as e:
        st.error(f"Error during code analysis: {str(e)}")

def get_chat_response(question):
    """Get a response from the RAG system."""
    try:
        with st.spinner("Generating response..."):
            response = st.session_state.rag_system.get_response(question)
            
            # Add to chat history
            st.session_state.chat_history.append((question, response))
            
            st.success("Response generated!")
            st.rerun()
            
    except Exception as e:
        st.error(f"Error generating response: {str(e)}")

def search_apis(search_term):
    """Search for APIs in the codebase."""
    try:
        with st.spinner("Searching APIs..."):
            results = st.session_state.code_analyzer.search_apis(
                st.session_state.repository_data,
                search_term
            )
            st.session_state.api_search_results = results
            st.success(f"Found {len(results)} APIs!")
            
    except Exception as e:
        st.error(f"Error searching APIs: {str(e)}")

if __name__ == "__main__":
    main() 