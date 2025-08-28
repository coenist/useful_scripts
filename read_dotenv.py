# Pythonscript om een .env bestand in te lezen

import os
from dotenv import load_dotenv
 
# .env laden
load_dotenv()
 
# Key ophalen
api_key = os.getenv("API_KEY")
 
