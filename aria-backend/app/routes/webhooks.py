from fastapi import APIRouter, Request
from pydantic import BaseModel

router = APIRouter(prefix="/api/webhooks", tags=["webhooks"])


class WhatsAppWebhookPayload(BaseModel):
    message: str
    from_number: str
    timestamp: str


@router.post("/whatsapp")
async def whatsapp_webhook(payload: dict):
    return {
        "status": "success",
        "message": "Webhook received (n8n integration to be implemented)"
    }


@router.get("/whatsapp")
async def whatsapp_webhook_verification(request: Request):
    return {"status": "ok"}
