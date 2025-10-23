from fastapi import APIRouter
from typing import List
from pydantic import BaseModel
from app.models import AISuggestion, Message, Product
from app.services.ai_service import (
    generate_response_suggestions,
    adjust_tone,
    suggest_products,
    correct_grammar
)

router = APIRouter(prefix="/api/ai", tags=["ai"])


class AISuggestionsRequest(BaseModel):
    conversation_id: str
    messages: List[Message]


class ToneAdjustmentRequest(BaseModel):
    text: str
    tone: str


class GrammarCorrectionRequest(BaseModel):
    text: str


@router.post("/suggestions", response_model=AISuggestion)
async def get_ai_suggestions(request: AISuggestionsRequest):
    return generate_response_suggestions(request.messages)


@router.post("/tone", response_model=AISuggestion)
async def adjust_message_tone(request: ToneAdjustmentRequest):
    return adjust_tone(request.text, request.tone)


@router.post("/products", response_model=List[Product])
async def get_product_suggestions(request: AISuggestionsRequest):
    return suggest_products(request.messages)


@router.post("/grammar", response_model=AISuggestion)
async def correct_message_grammar(request: GrammarCorrectionRequest):
    return correct_grammar(request.text)
