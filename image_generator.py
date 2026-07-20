import requests
import io
from PIL import Image
import os

# You can change the model to other supported text-to-image models on Hugging Face
API_URL = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1-5"

def generate_image(prompt: str, token: str, output_filename: str = "output.png"):
    """
    Generates an image from a text prompt using the Hugging Face Inference API.
    """
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"inputs": prompt}
    
    print(f"\nGenerating image for prompt: '{prompt}'")
    print("Sending request to Hugging Face API...")
    
    response = requests.post(API_URL, headers=headers, json=payload)
    
    if response.status_code == 200:
        image_bytes = response.content
        image = Image.open(io.BytesIO(image_bytes))
        image.save(output_filename)
        print(f"Image successfully saved as '{output_filename}' in {os.path.abspath(output_filename)}")
    else:
        print(f"Error: Failed to generate image. Status code: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    print("=== Image Generation with Pre-trained Models ===")
    
    # We use the Hugging Face API, so we need an access token
    print("\nTo use the Hugging Face Inference API, you need a free access token.")
    print("You can get one by signing up at https://huggingface.co/settings/tokens\n")
    
    hf_token = os.getenv("HF_TOKEN") or input("Please enter your Hugging Face Access Token:\n> ").strip()
    
    if not hf_token:
        print("Error: A Hugging Face token is required.")
        exit(1)
        
    user_prompt = input("Please enter a text description of the image you want to generate:\n> ").strip()
    
    if user_prompt:
        generate_image(user_prompt, hf_token)
    else:
        print("Error: Prompt cannot be empty. Please try again.")
