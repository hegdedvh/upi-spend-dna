from fastapi import FastAPI
from app.api.upload import router as upload_router

app = FastAPI(title="UPI Spend DNA")

app.include_router(upload_router)
