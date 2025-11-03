from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from app.routes.conversations import router as conversations_router
from app.routes.ai import router as ai_router
from app.routes.webhooks import router as webhooks_router
from app.routes.leads import router as leads_router


class ProxyHeaderMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        forwarded_proto = request.headers.get("x-forwarded-proto")
        if forwarded_proto:
            request.scope["scheme"] = forwarded_proto
        response = await call_next(request)
        return response


app = FastAPI(title="Aria AI Copilot API", version="1.0.0")

app.add_middleware(ProxyHeaderMiddleware)

# Disable CORS. Do not remove this for full-stack development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

app.include_router(conversations_router)
app.include_router(ai_router)
app.include_router(webhooks_router)
app.include_router(leads_router)


@app.get("/")
async def root():
    return {"message": "Aria AI Copilot API", "version": "1.0.0"}


@app.get("/healthz")
async def healthz():
    return {"status": "ok"}
