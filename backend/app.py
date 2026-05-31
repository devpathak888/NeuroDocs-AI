from fastapi import FastAPI
from routes.upload import router as upload_router

app = FastAPI(
    title="NeuroDocs AI",
    version="1.0.0"
)

app.include_router(upload_router)

@app.get("/")
def home():
    return {
        "message": "NeuroDocs AI Backend Running 🚀"
    }