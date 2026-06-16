# Shree - FastAPI Project

A simple FastAPI application with two basic endpoints.

## Features

- **Welcome API**: POST endpoint that takes a user's name and returns a welcome message
- **Goodbye API**: POST endpoint that takes a user's name and returns a goodbye message

## Setup

### Local Development

1. Clone the repository:
```bash
git clone https://github.com/devendracodes15/shree.git
cd shree
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

### 1. Welcome Endpoint
- **URL**: `/welcome`
- **Method**: POST
- **Request Body**:
```json
{
  "name": "Devendra"
}
```
- **Response**:
```json
{
  "message": "Welcome Devendra!!"
}
```

### 2. Goodbye Endpoint
- **URL**: `/goodbye`
- **Method**: POST
- **Request Body**:
```json
{
  "name": "Devendra"
}
```
- **Response**:
```json
{
  "message": "Goodbye Devendra!!"
}
```

### 3. Root Endpoint
- **URL**: `/`
- **Method**: GET
- **Response**:
```json
{
  "message": "Welcome to Shree API"
}
```

## API Documentation

Once the application is running, you can access:
- **Interactive API Docs**: http://localhost:8000/docs (Swagger UI)
- **Alternative Docs**: http://localhost:8000/redoc (ReDoc)

## Deployment on Render

### Steps to Deploy:

1. **Push code to GitHub** (Already done!)

2. **Create a Render Account**:
   - Go to [render.com](https://render.com)
   - Sign up and connect your GitHub account

3. **Create a New Web Service**:
   - Click "New" → "Web Service"
   - Connect your GitHub repository "shree"
   - Configure:
     - **Name**: shree-api (or your preferred name)
     - **Environment**: Python 3
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port 8000`

4. **Deploy**:
   - Click "Create Web Service"
   - Render will automatically deploy your application
   - You'll get a live URL (e.g., `https://shree-api.onrender.com`)

5. **Test Your Deployed API**:
   - Visit: `https://your-service-name.onrender.com/docs`
   - Use the Swagger UI to test your endpoints

## Testing with curl

### Welcome API:
```bash
curl -X POST "http://localhost:8000/welcome" \
  -H "Content-Type: application/json" \
  -d '{"name": "Devendra"}'
```

### Goodbye API:
```bash
curl -X POST "http://localhost:8000/goodbye" \
  -H "Content-Type: application/json" \
  -d '{"name": "Devendra"}'
```

## Notes

- The application listens on `0.0.0.0:8000` to work in containerized environments
- Make sure `requirements.txt` is in the root directory
- Render will automatically use the `main.py` file if Start Command points to it

## Author

Created by Devendra