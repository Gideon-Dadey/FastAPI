# VEEFY Backend API

This is a simple, modular backend for the VEEFY mobile app technical task. It handles image uploads and provides mock skin analysis data.

I've built this using **FastAPI** because it's fast to develop and gives us automatic documentation out of the box.

## How to get it running

1. **Set up your environment**
   I recommend using a virtual environment:
   ```bash
   python -m venv venv
   # On Windows
   .\venv\Scripts\activate
   # On Mac/Linux
   source venv/bin/activate
   ```

2. **Install what's needed**
   ```bash
   pip install -r requirements.txt
   ```

3. **Check the config**
   I've included a `.env` file with some defaults. You can change the `API_KEY` or the `UPLOAD_DIR` there if you need to.

4. **Launch the server**
   ```bash
   uvicorn app.main:app --reload
   ```
   Once it's running, you can find the interactive API docs at `http://localhost:8000/docs`.

## Using the API

The API uses a simple `X-API-KEY` header for authentication. The default key is `veefy_secret_key_2026`.

### 1. Upload an image
Send a `POST` to `/api/v1/upload` with your image. It checks for file type (JPEG/PNG) and ensures the file isn't larger than 5MB. You'll get back a unique `image_id`.

### 2. Analyze the image
Send a `POST` to `/api/v1/analyze` with the `image_id` you just got. It returns a mock analysis including skin type, detected issues, and a confidence score.

## A few notes on the implementation

- **Storage**: For this task, I'm just saving files locally in an `uploads/` folder. In a real production environment, I'd swap this out for something like AWS S3.
- **Security**: I added a basic API key check. It's not a full OAuth setup, but it keeps the endpoints from being completely public.
- **Organization**: I split everything into `routes`, `services`, and `core` config. This makes it a lot easier to test and maintain as the app grows.
- **Testing**: I included a `test_api.py` script. If the server is running, you can just run `python test_api.py` to see the whole flow in action.

## Running with Docker
If you prefer Docker, you can just build and run:
```bash
docker build -t veefy-api .
docker run -p 8000:8000 veefy-api
```
