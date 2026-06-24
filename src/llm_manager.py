"""LLM provider management (OpenAI/Google)."""

from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
import config


class LLMManager:
    """Manages LLM provider selection and initialization."""
    
    def __init__(self):
        """Initialize LLM manager based on provider."""
        self.provider = config.MODEL_PROVIDER
        self.llm = self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize LLM based on configured provider."""
        if self.provider == "openai":
            if not config.OPENAI_API_KEY:
                raise ValueError("OPENAI_API_KEY not set in .env file")
            
            return ChatOpenAI(
                api_key=config.OPENAI_API_KEY,
                model=config.LLM_MODEL,
                temperature=0.7
            )
        
        elif self.provider == "google":
            if not config.GOOGLE_API_KEY:
                raise ValueError("GOOGLE_API_KEY not set in .env file")
            
            return ChatGoogleGenerativeAI(
                api_key=config.GOOGLE_API_KEY,
                model=config.LLM_MODEL,
                temperature=0.7
            )
        
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")
    
    def get_llm(self):
        """Get LLM instance."""
        return self.llm
