import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL or generate one if not available."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def is_duplicate(filepath, content):
    """Check if file already exists with same content (avoid duplicates)."""
    if os.path.exists(filepath):
        with open(filepath, "rb") as f:
            existing_hash = hashlib.md5(f.read()).hexdigest()
        new_hash = hashlib.md5(content).hexdigest()
        return existing_hash == new_hash
    return False

def fetch_image(url):
    try:
        # Fetch image with timeout
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Check headers
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (Not an image): {url}")
            return
        
        # Create directory
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Get filename
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)
        
        # Check duplicates
        if is_duplicate(filepath, response.content):
            print(f"⚠ Duplicate skipped: {filename}")
            return
        
        # Save image
        with open(filepath, "wb") as f:
            f.write(response.content)
        
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Multiple URLs input
    urls = input("Please enter one or more image URLs (separated by commas): ").split(",")
    urls = [u.strip() for u in urls if u.strip()]
    
    for url in urls:
        fetch_image(url)
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
