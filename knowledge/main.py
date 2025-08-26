from fastapi import FastAPI
from api.main import router as api_router
from embeddings.index import re_rank_documents
app = FastAPI(
    title="Knowledge API",
    description="API for knowledge management",
    version="0.1.0"
)

app.include_router(api_router, prefix="/api")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001,log_level="critical", access_log=False)
  
