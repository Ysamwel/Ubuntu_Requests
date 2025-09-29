import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def get_file_hash(filepath):
    """Generate a hash of the file to detect duplicates."""
    hasher = hashlib.md5()
    with open(filepath, "rb") as f:
        buf = f.read()
        hasher.update(buf)
    return hasher.hexdigest()

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Ask for multiple URLs
    urls = input("Enter image URLs (separated by spaces): ").split()
    
    os.makedirs("Fetched_Images", exist_ok=True)
    
    saved_hashes = []
    
    for url in urls:
        try:
            response = requests.get(url, timeout=10, headers={"User-Agent": "UbuntuFetcher/1.0"})
            response.raise_for_status()
            
            # Check content type (only allow images)
            if "image" not in response.headers.get("Content-Type", ""):
                print(f"✗ Skipped (not an image): {url}")
                continue
            
            filename = get_filename_from_url(url)
            filepath = os.path.join("Fetched_Images", filename)
            
            # Save image temporarily to check duplicates
            with open(filepath, "wb") as f:
                f.write(response.content)
            
            file_hash = get_file_hash(filepath)
            if file_hash in saved_hashes:
                os.remove(filepath)  # remove duplicate
                print(f"⚠ Duplicate skipped: {filename}")
            else:
                saved_hashes.append(file_hash)
                print(f"✓ Successfully fetched: {filename}")
                print(f"✓ Image saved to {filepath}")
                
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
    
    print("\nConnection strengthened. Community enriched. 🫶")

if __name__ == "__main__":
    main()
