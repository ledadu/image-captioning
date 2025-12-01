#!/usr/bin/env python3
"""
Image Captioning Batch Script
Generates text descriptions for images using OpenRouter API
"""

import os
import sys
import json
import base64
import argparse
from pathlib import Path
from dotenv import load_dotenv
import requests


# Supported image extensions
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}


def load_config(batch_folder):
    """Load configuration from batch folder"""
    config_path = Path(batch_folder) / 'config.json'

    if not config_path.exists():
        print(f"Error: config.json not found in {batch_folder}")
        print("Please copy config.example.json to your batch folder and customize it.")
        sys.exit(1)

    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)

    # Validate config
    if 'model' not in config:
        print("Error: 'model' not specified in config.json")
        sys.exit(1)

    if 'prompt' not in config:
        print("Error: 'prompt' not specified in config.json")
        sys.exit(1)

    return config


def encode_image_to_base64(image_path):
    """Encode image to base64 string"""
    with open(image_path, 'rb') as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')


def get_image_mime_type(image_path):
    """Get MIME type from image extension"""
    ext = Path(image_path).suffix.lower()
    mime_types = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.bmp': 'image/bmp',
        '.webp': 'image/webp'
    }
    return mime_types.get(ext, 'image/jpeg')


def caption_image(image_path, config, api_key):
    """Generate caption for a single image using OpenRouter API"""

    # Encode image
    base64_image = encode_image_to_base64(image_path)
    mime_type = get_image_mime_type(image_path)

    # Prepare request
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": config['model'],
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": config['prompt']
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{mime_type};base64,{base64_image}"
                        }
                    }
                ]
            }
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        response.raise_for_status()

        result = response.json()
        caption = result['choices'][0]['message']['content']
        return caption.strip()

    except requests.exceptions.RequestException as e:
        print(f"Error calling OpenRouter API: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        return None


def find_images(images_folder):
    """Find all images in the folder"""
    images_folder = Path(images_folder)

    if not images_folder.exists():
        print(f"Error: Images folder not found: {images_folder}")
        return []

    images = []
    for file in images_folder.iterdir():
        if file.is_file() and file.suffix.lower() in IMAGE_EXTENSIONS:
            images.append(file)

    return sorted(images)


def process_batch(batch_folder, skip_existing=False):
    """Process all images in a batch folder"""

    # Load environment variables
    load_dotenv()
    api_key = os.getenv('OPENROUTER_API_KEY')

    if not api_key:
        print("Error: OPENROUTER_API_KEY not found in environment")
        print("Please create a .env file with your API key")
        print("You can copy .env.example and fill in your key")
        sys.exit(1)

    # Load config
    batch_path = Path(batch_folder)
    config = load_config(batch_path)

    # Find images
    images_folder = batch_path / 'images'
    images = find_images(images_folder)

    if not images:
        print(f"No images found in {images_folder}")
        return

    print(f"Found {len(images)} image(s) to process")
    print(f"Using model: {config['model']}")
    print(f"Prompt: {config['prompt'][:100]}...")
    print("-" * 80)

    # Process each image
    processed = 0
    skipped = 0
    errors = 0

    for i, image_path in enumerate(images, 1):
        txt_path = image_path.with_suffix('.txt')

        # Skip if txt already exists
        if skip_existing and txt_path.exists():
            print(f"[{i}/{len(images)}] Skipping {image_path.name} (caption exists)")
            skipped += 1
            continue

        print(f"[{i}/{len(images)}] Processing {image_path.name}...", end=' ')

        caption = caption_image(image_path, config, api_key)

        if caption:
            # Save caption to txt file
            with open(txt_path, 'w', encoding='utf-8') as f:
                f.write(caption)
            print("✓")
            processed += 1
        else:
            print("✗ (error)")
            errors += 1

    print("-" * 80)
    print(f"Processing complete!")
    print(f"  Processed: {processed}")
    if skipped > 0:
        print(f"  Skipped: {skipped}")
    if errors > 0:
        print(f"  Errors: {errors}")


def main():
    parser = argparse.ArgumentParser(
        description='Generate image captions using OpenRouter API'
    )
    parser.add_argument(
        'batch_folder',
        help='Path to batch folder (e.g., batches/batch1)'
    )
    parser.add_argument(
        '--skip-existing',
        action='store_true',
        help='Skip images that already have a .txt file'
    )

    args = parser.parse_args()

    process_batch(args.batch_folder, skip_existing=args.skip_existing)


if __name__ == '__main__':
    main()
