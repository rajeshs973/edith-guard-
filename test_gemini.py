import requests
import os
from dotenv import load_dotenv

load_dotenv('backend/.env')
url = f'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-lite:generateContent?key={os.getenv("GEMINI_API_KEY")}'
res = requests.post(url, json={'contents': [{'parts': [{'text': 'Hello'}]}]})
print(res.json())
