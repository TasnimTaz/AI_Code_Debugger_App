import os
from google import genai
from dotenv import load_dotenv


load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=my_api_key)

def generating_Hints(images):
    
    promt = """ Given an image of code, provide hints to solve the problem
                by explaining the correct approach, identifying mistakes, and 
                suggesting logical steps. Do not output the full solution code.
            """
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images,promt]
    )
    return response.text

def generating_Solutions(images):
    
    promt = """ Given an image containing code, fully solve the problem by correcting 
                errors and implementing the correct logic. Provide a complete working 
                solution with explanation of the approach and fixes applied.
            """
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [*images,promt]
    )
    return response.text