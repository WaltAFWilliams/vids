import time
from google import genai
from google.genai import types
from dotenv import load_dotenv
import logging
from PIL import Image
from io import BytesIO
import os
import base64
load_dotenv()

logging.basicConfig(level=logging.INFO)
client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def create_images(prompt: str, config: types.GenerateContentConfig):
  n = config.number_of_images
  logging.info(f'creating {n} images with following prompt:{prompt[:20]}')
  
  response = client.models.generate_images(
      model="imagen-4.0-fast-generate-001",
      prompt=prompt,
      config=config
  )

  for i in response.generated_images:
    i.image.show()
  
  return response.generated_images