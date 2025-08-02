import os
from typing import Optional

class Config:
    """Configuration class for the Code Documentation RAG System."""
    
    # GitHub Configuration
    GITHUB_TOKEN: Optional[str] = os.getenv('GITHUB_TOKEN')
    
    # OpenAI Configuration (optional)
    OPENAI_API_KEY: Optional[str] = os.getenv('OPENAI_API_KEY')
    
    # Application Configuration
    DEBUG: bool = os.getenv('DEBUG', 'False').lower() == 'true'
    LOG_LEVEL: str = os.getenv('LOG_LEVEL', 'INFO')
    
    # Vector Database Configuration
    CHROMA_DB_PATH: str = os.getenv('CHROMA_DB_PATH', './chroma_db')
    EMBEDDING_MODEL: str = os.getenv('EMBEDDING_MODEL', 'all-MiniLM-L6-v2')
    
    # Processing Configuration
    MAX_FILE_SIZE: int = int(os.getenv('MAX_FILE_SIZE', '1048576'))  # 1MB
    CHUNK_SIZE: int = int(os.getenv('CHUNK_SIZE', '1000'))
    CHUNK_OVERLAP: int = int(os.getenv('CHUNK_OVERLAP', '200'))
    
    # Supported file extensions
    SUPPORTED_EXTENSIONS = {
        '.py', '.js', '.ts', '.jsx', '.tsx', '.java', '.cpp', '.c', '.h', '.hpp',
        '.cs', '.php', '.rb', '.go', '.rs', '.swift', '.kt', '.scala', '.clj',
        '.hs', '.ml', '.fs', '.vb', '.sql', '.sh', '.bash', '.zsh', '.fish',
        '.r', '.m', '.mm', '.pl', '.pm', '.tcl', '.lua', '.dart', '.elm'
    }
    
    # Skip files
    SKIP_FILES = {
        '.git', '.gitignore', '.DS_Store', '.env', '.env.local',
        'README.md', 'LICENSE', 'requirements.txt', 'package.json',
        'yarn.lock', 'package-lock.json', 'poetry.lock', 'Pipfile.lock'
    }
    
    # Language mapping
    LANGUAGE_MAP = {
        '.py': 'Python',
        '.js': 'JavaScript',
        '.ts': 'TypeScript',
        '.jsx': 'React JSX',
        '.tsx': 'React TSX',
        '.java': 'Java',
        '.cpp': 'C++',
        '.c': 'C',
        '.h': 'C Header',
        '.hpp': 'C++ Header',
        '.cs': 'C#',
        '.php': 'PHP',
        '.rb': 'Ruby',
        '.go': 'Go',
        '.rs': 'Rust',
        '.swift': 'Swift',
        '.kt': 'Kotlin',
        '.scala': 'Scala',
        '.clj': 'Clojure',
        '.hs': 'Haskell',
        '.ml': 'OCaml',
        '.fs': 'F#',
        '.vb': 'Visual Basic',
        '.sql': 'SQL',
        '.sh': 'Shell',
        '.bash': 'Bash',
        '.zsh': 'Zsh',
        '.fish': 'Fish',
        '.r': 'R',
        '.m': 'Objective-C',
        '.mm': 'Objective-C++',
        '.pl': 'Perl',
        '.pm': 'Perl Module',
        '.tcl': 'Tcl',
        '.lua': 'Lua',
        '.dart': 'Dart',
        '.elm': 'Elm'
    }
    
    @classmethod
    def validate(cls) -> bool:
        """Validate configuration settings."""
        # Check if required directories exist or can be created
        try:
            os.makedirs(cls.CHROMA_DB_PATH, exist_ok=True)
        except Exception as e:
            print(f"Error creating ChromaDB directory: {e}")
            return False
        
        return True
    
    @classmethod
    def get_language(cls, extension: str) -> str:
        """Get language name from file extension."""
        return cls.LANGUAGE_MAP.get(extension.lower(), 'Unknown')
    
    @classmethod
    def is_supported_file(cls, filename: str) -> bool:
        """Check if file is supported based on extension."""
        _, ext = os.path.splitext(filename)
        return ext.lower() in cls.SUPPORTED_EXTENSIONS
    
    @classmethod
    def should_skip_file(cls, filename: str) -> bool:
        """Check if file should be skipped."""
        return filename in cls.SKIP_FILES 