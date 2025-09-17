import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url):
    """Extract filename from URL or generate a fallback name."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    return filename if filename else "downloaded_image.jpg"

def is_duplicate(filepath, content):
    """Check if a file with the same hash already exists."""
    if not os.path.exists(filepath):
        return False
    
    # Compare file hashes
    with open(filepath, 'rb') as f:
        existing_hash = hashlib.md5(f.read()).hexdigest()
    new_hash = hashlib.md5(content).hexdigest()
    
    return existing_hash == new_hash

def fetch_image(url):
    """Download and save an image from a URL with safety checks."""
    try:
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()
        
        # Security precaution: Check Content-Type
        content_type = response.headers.get("Content-Type", "")
        if "image" not in content_type.lower():
            print(f"✗ Skipping {url} (not an image, got {content_type})")
            return
        
        # Prepare filename and path
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)
        
        # Prevent duplicates
        if is_duplicate(filepath, response.content):
            print(f"⚠ Duplicate detected, skipping: {filename}")
            return
        
        # Save file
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
    
    # Ensure directory exists
    os.makedirs("Fetched_Images", exist_ok=True)
    
    # Accept multiple URLs
    urls = input("Please enter image URL(s) (comma separated): ").split(",")
    urls = [u.strip() for u in urls if u.strip()]
    
    for url in urls:
        fetch_image(url)
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()