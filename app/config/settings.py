from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    banking_api_url: str = 'http://127.0.0.1:8002'
    mcp_host: str = '127.0.0.1'
    mcp_port: int = 8001
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

settings = Settings()
