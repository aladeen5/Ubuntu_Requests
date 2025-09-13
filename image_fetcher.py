import os
import requests
from urllib.parse import urlparse
import uuid

# Step 1: Prompt the user for a URL
url = input("🔗 Enter the image URL: ")

# Step 2: Create directory if it doesn't exist
output_dir = "Fetched_Images"
os.makedirs(output_dir, exist_ok=True)

try:
    # Step 3: Fetch the image
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    # ✅ Check if response is an image
    content_type = response.headers.get("Content-Type", "")
    if "image" not in content_type:
        raise ValueError(f"❌ The URL does not point to an image (Content-Type: {content_type})")

    # ✅ Check if we actually received content
    if not response.content:
        raise ValueError("❌ The image file is empty or could not be downloaded.")

    # Step 4: Extract filename from URL
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:  # Generate unique name if URL has no filename
        filename = f"image_{uuid.uuid4().hex}.jpg"

    # Step 5: Save image to directory
    file_path = os.path.join(output_dir, filename)
    with open(file_path, "wb") as f:
        f.write(response.content)

    print(f"✅ Image successfully saved as {file_path}")

except requests.exceptions.MissingSchema:
    print("❌ Invalid URL format. Please include 'http://' or 'https://'.")
except requests.exceptions.Timeout:
    print("⏳ The request timed out. Please try again with a faster connection.")
except requests.exceptions.HTTPError as e:
    print(f"❌ HTTP Error: {e}")
except requests.exceptions.RequestException as e:
    print(f"⚠️ Request failed: {e}")
except ValueError as e:
    print(f"{e}")  # Custom image validation errors
except Exception as e:
    print(f"⚠️ Unexpected error: {e}")
