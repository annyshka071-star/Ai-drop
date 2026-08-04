from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from app.core.config import settings

app = FastAPI(title=settings.app_name, version="1.0.0", openapi_url="/openapi.json", docs_url="/docs")
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "api"}

@app.get("/products", tags=["catalog"])
async def products() -> list[dict[str, object]]:
    return [{"slug":"sonicpods-pro","title":"SonicPods Pro ANC","price":89,"stock":340}]
