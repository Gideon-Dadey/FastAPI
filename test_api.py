import httpx
import os

BASE_URL = "http://localhost:8000/api/v1"
HEADERS = {"X-API-KEY": "veefy_secret_key_2026"}

def test_api():
    response = httpx.get("http://localhost:8000/")
    print(f"Health Check: {response.json()}")

    # We'll create a tiny 1-pixel PNG to test the upload.
    test_file_path = "test_image.png"
    with open(test_file_path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82")

    with open(test_file_path, "rb") as f:
        files = {"file": ("test_image.png", f, "image/png")}
        response = httpx.post(f"{BASE_URL}/upload", headers=HEADERS, files=files)
        print(f"Upload Response: {response.json()}")
        image_id = response.json().get("image_id")

    if image_id:
        response = httpx.post(f"{BASE_URL}/analyze", headers=HEADERS, json={"image_id": image_id})
        print(f"Analysis Response: {response.json()}")

    if os.path.exists(test_file_path):
        os.remove(test_file_path)

if __name__ == "__main__":
    print("Run the server first with: uvicorn app.main:app --reload")
    test_api()
