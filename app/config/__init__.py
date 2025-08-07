from pydantic_settings import BaseSettings
import os
from dotenv import find_dotenv



class Settings(BaseSettings):

    OPENAI_API_KEY: str
    PINECONE_API_KEY: str
    NAMESPACE: str = 'rag'

    model_config = {'extra': 'allow'}

settings = Settings(_env_file=find_dotenv('.env'))

print(settings.model_dump())


os.environ.update(settings.model_dump())


