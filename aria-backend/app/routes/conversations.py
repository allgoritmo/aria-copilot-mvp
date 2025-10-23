from fastapi import APIRouter, HTTPException
from typing import List
from app.models import Conversation, Message, MessageCreate, MessageType
from app.storage import (
    get_all_conversations,
    get_conversation,
    get_messages,
    add_message
)
from datetime import datetime
import uuid

router = APIRouter(prefix="/api/conversations", tags=["conversations"])


@router.get("", response_model=List[Conversation])
async def list_conversations():
    return get_all_conversations()


@router.get("/{conversation_id}", response_model=Conversation)
async def get_conversation_detail(conversation_id: str):
    conversation = get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversation


@router.get("/{conversation_id}/messages", response_model=List[Message])
async def list_messages(conversation_id: str):
    conversation = get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return get_messages(conversation_id)


@router.post("/{conversation_id}/messages", response_model=Message)
async def create_message(conversation_id: str, message_data: MessageCreate):
    conversation = get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    new_message = Message(
        id=str(uuid.uuid4()),
        conversation_id=conversation_id,
        sender_type=message_data.sender_type,
        sender_name=message_data.sender_name,
        content=message_data.content,
        timestamp=datetime.now()
    )
    
    return add_message(conversation_id, new_message)
