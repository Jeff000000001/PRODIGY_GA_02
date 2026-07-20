# Image Generation with Pre-trained Models

This is a beginner-friendly Python project that uses the Hugging Face Inference API to generate images from text descriptions (prompts). By using the API, we avoid downloading gigabytes of model weights to your local machine!

## How does it work?

Instead of running a heavy artificial intelligence model like Stable Diffusion on your own computer, this script sends your text prompt to Hugging Face's servers. Their powerful computers generate the image and send it back to you, which is then saved as a file on your computer.

This is much faster to set up and requires very little storage space and processing power on your end.

## Prerequisites
- Python 3.8+
- An internet connection
- A free Hugging Face account

## Getting a Hugging Face Token
To use the Inference API, you will need a free access token:
1. Go to [Hugging Face](https://huggingface.co/) and create an account or log in.
2. Go to your settings, then to the **Access Tokens** section (or visit [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)).
3. Create a new token (Read access is sufficient) and copy it. You will need to paste this when running the script.

## Installation

1. It is recommended to create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Python script:
   ```bash
   python image_generator.py
   ```

2. When prompted, enter your Hugging Face Access Token. *(Alternatively, you can set it as an environment variable named `HF_TOKEN`)*.

3. Enter a detailed description of the image you want to generate.

4. Wait a few moments for the API to process your request.

5. Once finished, the generated image will be saved in the same directory as `output.png`.

## Note

This project uses a pretrained Stable Diffusion model from Hugging Face.

The model weights are not included in this repository because they are several gigabytes in size.

When the project is run for the first time, the required model files are automatically downloaded and cached locally.
