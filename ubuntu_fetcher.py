"""
Ubuntu-Inspired Image Fetcher
------------------------------
"I am because we are"

This script fetches an image from the internet and saves it locally.
It embodies Ubuntu values:
- Community: connects to the global web community
- Respect: handles errors gracefully
- Sharing: organizes fetched images for reuse
- Practicality: creates a useful tool
"""

import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Prompt user for URL
    url = input("Enter the image URL: ").strip()

    # Directory for storing fetched images
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        # Fetch image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename is empty, generate one
        if not filename:
            filename = "image.jpg"

        filepath = os.path.join(folder, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f" Image successfully fetched and saved to {filepath}")

    except requests.exceptions.MissingSchema:
        print("Error: Invalid URL format. Please include http:// or https://")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error occurred: {e}")
    except requests.exceptions.ConnectionError:
        print(" Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print(" Request timed out. Try again later.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


if __name__ == "__main__":
    fetch_image()