from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # IBM watsonx.ai
    watsonx_api_key: str
    watsonx_project_id: str
    watsonx_url: str = "https://us-south.ml.cloud.ibm.com"
    watsonx_model: str = "ibm/granite-3-8b-instruct"
    watsonx_max_tokens: int = 300
    watsonx_temperature: float = 0.7
    watsonx_top_p: float = 1.0
    watsonx_top_k: int = 50
    
    # IBM Cloudant
    cloudant_url: str
    cloudant_api_key: str
    cloudant_username: str
    cloudant_db_sessions: str = "viva_sessions"
    cloudant_db_questions: str = "viva_questions"
    cloudant_db_results: str = "viva_results"
    
    # Application
    backend_port: int = 8000
    cors_origins: str = "http://localhost:3000"
    max_questions_per_session: int = 5
    session_timeout_minutes: int = 30
    enable_question_cache: bool = True
    
    # Development
    debug: bool = True
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()

# Made with Bob
