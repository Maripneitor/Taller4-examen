import uvicorn
from src.main import app

if __name__ == "__main__":
    print("Starting FastAPI API...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
