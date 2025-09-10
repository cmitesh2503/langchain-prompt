import os
from dotenv import load_dotenv

# Force loading from the exact path
dotenv_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(dotenv_path)

token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
print("Token from env:", token)