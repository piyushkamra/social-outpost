"""Ask Gemini for the picture, then place it in the Hindi banner. Env: GEMINI_API_KEY"""
import subprocess, sys
from google import genai
from google.genai import types
PROMPT = ("Devotional image of Lord Hanuman giving blessings, right hand raised in abhaya mudra, "
          "golden gada in left hand, calm kind face, traditional Indian temple art, saffron and "
          "golden light, respectful and majestic, face in upper centre, no text")
reply = genai.Client().models.generate_content(
    model="gemini-3.1-flash-image", contents=PROMPT,
    config=types.GenerateContentConfig(response_modalities=["TEXT", "IMAGE"],
        image_config=types.ImageConfig(aspect_ratio="1:1")))
images = [p.inline_data.data for p in (reply.parts or []) if p.inline_data]
if not images: sys.exit("Gemini returned no image; run again or change the prompt")
with open("hanuman_ai.png", "wb") as f: f.write(images[-1])
subprocess.run([sys.executable, "hanuman.py", "hanuman_ai.png"], check=True)
print("Ready: hanuman-2027.jpg (check face and hands before posting)")
