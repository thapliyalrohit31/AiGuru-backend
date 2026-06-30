from dotenv import load_dotenv
import os

load_dotenv()


OPEN_AI_KEY = os.getenv("OPENAI_API_KEY")
SECRET_KEY  = os.getenv("SECRET_KEY","supretsecretkey")
ALGORITHM = os.getenv("ALGORITHM","HS256")
ACCESS_TOKEN_EXPIRE_MINUTES  = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES",60))

