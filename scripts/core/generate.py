#!/usr/bin/env python3
import requests
import os
import argparse
import sys
import base64
from datetime import datetime
from dotenv import load_dotenv

# Load .env file
load_dotenv()

API_HOST = os.getenv('API_HOST', 'https://api.stability.ai')
API_KEY = os.getenv("STABILITY_API_KEY")

if not API_KEY:
    print("Error: STABILITY_API_KEY environment variable not set.")
    print("Tip: Check your .env file or export the variable.")
    sys.exit(1)

def generate_image(prompt, output_dir, negative_prompt=None, model="stable-diffusion-xl-1024-v1-0", aspect_ratio="1:1", steps=40, cfg_scale=5.0):
    url = f"{API_HOST}/v1/generation/{model}/text-to-image"
    
    body = {
        "steps": steps,
        "width": 1024,
        "height": 1024,
        "seed": 0,
        "cfg_scale": cfg_scale,
        "samples": 1,
        "text_prompts": [
            {
                "text": prompt,
                "weight": 1
            }
        ],
    }

    # Add Negative Prompt (Weight -1)
    if negative_prompt:
        body["text_prompts"].append({
            "text": negative_prompt,
            "weight": -1
        })

    # Aspect ratio logic
    if aspect_ratio == "16:9":
        body["width"] = 1216
        body["height"] = 832
    elif aspect_ratio == "9:16":
        body["width"] = 832
        body["height"] = 1216

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    }

    print(f"Generating: '{prompt}'")
    if negative_prompt:
        print(f"Negative:   '{negative_prompt}'")
    print(f"Model:      {model} | Steps: {steps} | CFG: {cfg_scale}")

    response = requests.post(url, headers=headers, json=body)

    if response.status_code != 200:
        print(f"Error: {response.text}")
        sys.exit(1)

    data = response.json()
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    paths = []
    
    for i, image in enumerate(data["artifacts"]):
        filename = f"{timestamp}_{i}.png"
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, "wb") as f:
            f.write(base64.b64decode(image["base64"]))
        
        print(f"Saved: {filepath}")
        paths.append(filepath)
    
    # Auto-Cleanup: Keep only last 20 images
    try:
        files = [os.path.join(output_dir, f) for f in os.listdir(output_dir) if f.endswith(".png")]
        files.sort(key=os.path.getmtime)
        
        retention_limit = 20
        if len(files) > retention_limit:
            removed = files[:len(files) - retention_limit]
            for f in removed:
                os.remove(f)
                print(f"Auto-Clean: Removed old file {os.path.basename(f)}")
    except Exception as e:
        print(f"Cleanup warning: {e}")
        
    return paths

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate images via Stability AI")
    parser.add_argument("prompt", help="Text description of the image")
    parser.add_argument("--output", default="./assets/generated", help="Output directory")
    parser.add_argument("--negative", help="Negative prompt (things to avoid)")
    parser.add_argument("--ratio", default="1:1", choices=["1:1", "16:9", "9:16"], help="Aspect Ratio")
    parser.add_argument("--steps", type=int, default=40, help="Generation steps (30-50)")
    parser.add_argument("--cfg", type=float, default=5.0, help="CFG Scale (Prompt adherence)")
    
    args = parser.parse_args()
    
    os.makedirs(args.output, exist_ok=True)
    generate_image(
        args.prompt, 
        args.output, 
        negative_prompt=args.negative,
        aspect_ratio=args.ratio,
        steps=args.steps,
        cfg_scale=args.cfg
    )
