from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from enum import Enum


class MessageType(str, Enum):
    USER = "USER"
    CUSTOMER = "CUSTOMER"
    BOT = "BOT"


class ConversationStatus(str, Enum):
    WAITING = "WAITING"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"


class Message(BaseModel):
    id: str
    conversation_id: str
    sender_type: MessageType
    sender_name: str
    content: str
    timestamp: datetime

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class Conversation(BaseModel):
    id: str
    customer_name: str
    customer_phone: str
    status: ConversationStatus
    last_message: Optional[str] = None
    last_message_time: Optional[datetime] = None
    unread_count: int = 0

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class MessageCreate(BaseModel):
    content: str
    sender_type: MessageType = MessageType.USER
    sender_name: str = "Agente"


class AISuggestion(BaseModel):
    type: str
    suggestions: list[str]
    confidence: float


class Product(BaseModel):
    id: str
    name: str
    price: float
    description: str
    category: str
