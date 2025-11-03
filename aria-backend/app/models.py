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


class LeadTier(str, Enum):
    GOLD = "GOLD"
    SILVER = "SILVER"
    BRONZE = "BRONZE"
    LOW = "LOW"


class LeadStatus(str, Enum):
    NEW = "NEW"
    CONTACTED = "CONTACTED"
    QUALIFIED = "QUALIFIED"
    CONVERTED = "CONVERTED"
    LOST = "LOST"


class LeadOrigin(str, Enum):
    WIDGET = "WIDGET"
    TYPEFORM = "TYPEFORM"
    WHATSAPP = "WHATSAPP"
    MANUAL = "MANUAL"


class Lead(BaseModel):
    id: str
    name: str
    email: str
    phone: str
    company: Optional[str] = None
    tier: LeadTier
    score: int
    status: LeadStatus
    origin: LeadOrigin
    conversation_count: int = 0
    created_at: datetime
    updated_at: datetime

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class LeadMetrics(BaseModel):
    total_leads: int
    qualified_leads: int
    conversions: int
    conversations: int
    leads_change: float
    qualified_change: float
    conversions_change: float
    conversations_change: float


class LeadStats(BaseModel):
    tier_distribution: dict[str, float]
    origin_distribution: dict[str, float]
    leads_over_time: list[dict]
