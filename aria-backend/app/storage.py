from typing import Dict, List
from datetime import datetime, timedelta
from app.models import Conversation, Message, ConversationStatus, MessageType, Lead, LeadTier, LeadStatus, LeadOrigin
import random


conversations_db: Dict[str, Conversation] = {}
messages_db: Dict[str, List[Message]] = {}
leads_db: Dict[str, Lead] = {}


def init_mock_data():
    now = datetime.now()
    
    conversations_db.clear()
    messages_db.clear()
    
    conv1 = Conversation(
        id="1",
        customer_name="Maria Silva",
        customer_phone="+55 11 98765-4321",
        status=ConversationStatus.IN_PROGRESS,
        last_message="Estou interessada nos notebooks da promoção",
        last_message_time=now - timedelta(minutes=5),
        unread_count=1
    )
    
    conv2 = Conversation(
        id="2",
        customer_name="João Santos",
        customer_phone="+55 21 97654-3210",
        status=ConversationStatus.WAITING,
        last_message="Gostaria de agendar uma visita",
        last_message_time=now - timedelta(hours=2),
        unread_count=2
    )
    
    conv3 = Conversation(
        id="3",
        customer_name="Ana Costa",
        customer_phone="+55 31 96543-2109",
        status=ConversationStatus.RESOLVED,
        last_message="Muito obrigada pela ajuda!",
        last_message_time=now - timedelta(days=1),
        unread_count=0
    )
    
    conversations_db["1"] = conv1
    conversations_db["2"] = conv2
    conversations_db["3"] = conv3
    
    messages_db["1"] = [
        Message(
            id="1-1",
            conversation_id="1",
            sender_type=MessageType.CUSTOMER,
            sender_name="Maria Silva",
            content="Olá! Estou procurando um notebook para trabalho",
            timestamp=now - timedelta(minutes=10)
        ),
        Message(
            id="1-2",
            conversation_id="1",
            sender_type=MessageType.USER,
            sender_name="Agente",
            content="Olá Maria! Que ótimo, temos várias opções excelentes. Qual é o seu orçamento e uso principal?",
            timestamp=now - timedelta(minutes=9)
        ),
        Message(
            id="1-3",
            conversation_id="1",
            sender_type=MessageType.CUSTOMER,
            sender_name="Maria Silva",
            content="Preciso para trabalhar com design gráfico. Meu orçamento é de até R$ 5.000",
            timestamp=now - timedelta(minutes=8)
        ),
        Message(
            id="1-4",
            conversation_id="1",
            sender_type=MessageType.USER,
            sender_name="Agente",
            content="Perfeito! Para design gráfico, recomendo notebooks com processador i7 ou superior e placa de vídeo dedicada.",
            timestamp=now - timedelta(minutes=7)
        ),
        Message(
            id="1-5",
            conversation_id="1",
            sender_type=MessageType.CUSTOMER,
            sender_name="Maria Silva",
            content="Estou interessada nos notebooks da promoção",
            timestamp=now - timedelta(minutes=5)
        ),
    ]
    
    messages_db["2"] = [
        Message(
            id="2-1",
            conversation_id="2",
            sender_type=MessageType.CUSTOMER,
            sender_name="João Santos",
            content="Boa tarde! Vocês atendem na zona sul?",
            timestamp=now - timedelta(hours=2, minutes=30)
        ),
        Message(
            id="2-2",
            conversation_id="2",
            sender_type=MessageType.USER,
            sender_name="Agente",
            content="Boa tarde João! Sim, atendemos toda a zona sul do Rio de Janeiro.",
            timestamp=now - timedelta(hours=2, minutes=20)
        ),
        Message(
            id="2-3",
            conversation_id="2",
            sender_type=MessageType.CUSTOMER,
            sender_name="João Santos",
            content="Gostaria de agendar uma visita",
            timestamp=now - timedelta(hours=2)
        ),
    ]
    
    messages_db["3"] = [
        Message(
            id="3-1",
            conversation_id="3",
            sender_type=MessageType.CUSTOMER,
            sender_name="Ana Costa",
            content="Olá, comprei um produto ontem e estou com dúvidas",
            timestamp=now - timedelta(days=1, hours=3)
        ),
        Message(
            id="3-2",
            conversation_id="3",
            sender_type=MessageType.USER,
            sender_name="Agente",
            content="Olá Ana! Claro, estou aqui para ajudar. Qual é sua dúvida?",
            timestamp=now - timedelta(days=1, hours=2, minutes=55)
        ),
        Message(
            id="3-3",
            conversation_id="3",
            sender_type=MessageType.CUSTOMER,
            sender_name="Ana Costa",
            content="Como faço para configurar o produto?",
            timestamp=now - timedelta(days=1, hours=2, minutes=50)
        ),
        Message(
            id="3-4",
            conversation_id="3",
            sender_type=MessageType.USER,
            sender_name="Agente",
            content="Vou te enviar o manual de configuração por email. É bem simples!",
            timestamp=now - timedelta(days=1, hours=2, minutes=45)
        ),
        Message(
            id="3-5",
            conversation_id="3",
            sender_type=MessageType.CUSTOMER,
            sender_name="Ana Costa",
            content="Muito obrigada pela ajuda!",
            timestamp=now - timedelta(days=1, hours=2, minutes=40)
        ),
    ]
    
    mock_leads_data = [
        {"name": "Maria Silva", "email": "maria@example.com", "phone": "(11) 99999-9999", "company": "Tech Corp", "tier": LeadTier.GOLD, "score": 95, "status": LeadStatus.QUALIFIED, "origin": LeadOrigin.WIDGET, "conversation_count": 5},
        {"name": "João Santos", "email": "joao@example.com", "phone": "(11) 88888-8888", "company": "Marketing LTDA", "tier": LeadTier.SILVER, "score": 75, "status": LeadStatus.CONTACTED, "origin": LeadOrigin.TYPEFORM, "conversation_count": 3},
        {"name": "Ana Costa", "email": "ana@example.com", "phone": "(11) 77777-7777", "company": "Sales Inc", "tier": LeadTier.BRONZE, "score": 55, "status": LeadStatus.NEW, "origin": LeadOrigin.WHATSAPP, "conversation_count": 1},
        {"name": "Pedro Oliveira", "email": "pedro@example.com", "phone": "(11) 66666-6666", "company": None, "tier": LeadTier.GOLD, "score": 92, "status": LeadStatus.CONVERTED, "origin": LeadOrigin.WIDGET, "conversation_count": 8},
        {"name": "Carla Mendes", "email": "carla@example.com", "phone": "(11) 55555-5555", "company": "Design Studio", "tier": LeadTier.SILVER, "score": 78, "status": LeadStatus.QUALIFIED, "origin": LeadOrigin.TYPEFORM, "conversation_count": 4},
        {"name": "Lucas Ferreira", "email": "lucas@example.com", "phone": "(11) 44444-4444", "company": "E-commerce SA", "tier": LeadTier.BRONZE, "score": 60, "status": LeadStatus.CONTACTED, "origin": LeadOrigin.WIDGET, "conversation_count": 2},
        {"name": "Juliana Souza", "email": "juliana@example.com", "phone": "(11) 33333-3333", "company": None, "tier": LeadTier.LOW, "score": 35, "status": LeadStatus.NEW, "origin": LeadOrigin.MANUAL, "conversation_count": 0},
        {"name": "Rafael Lima", "email": "rafael@example.com", "phone": "(11) 22222-2222", "company": "Consulting Group", "tier": LeadTier.GOLD, "score": 88, "status": LeadStatus.QUALIFIED, "origin": LeadOrigin.WIDGET, "conversation_count": 6},
        {"name": "Fernanda Rocha", "email": "fernanda@example.com", "phone": "(11) 11111-1111", "company": "Fashion Brand", "tier": LeadTier.SILVER, "score": 72, "status": LeadStatus.CONVERTED, "origin": LeadOrigin.WHATSAPP, "conversation_count": 7},
        {"name": "Marcos Alves", "email": "marcos@example.com", "phone": "(11) 99999-1111", "company": None, "tier": LeadTier.BRONZE, "score": 58, "status": LeadStatus.NEW, "origin": LeadOrigin.TYPEFORM, "conversation_count": 1},
        {"name": "Patricia Costa", "email": "patricia@example.com", "phone": "(11) 88888-2222", "company": "Financial Services", "tier": LeadTier.GOLD, "score": 90, "status": LeadStatus.QUALIFIED, "origin": LeadOrigin.WIDGET, "conversation_count": 5},
        {"name": "Roberto Silva", "email": "roberto@example.com", "phone": "(11) 77777-3333", "company": "Tech Startup", "tier": LeadTier.SILVER, "score": 70, "status": LeadStatus.CONTACTED, "origin": LeadOrigin.TYPEFORM, "conversation_count": 3},
        {"name": "Amanda Santos", "email": "amanda@example.com", "phone": "(11) 66666-4444", "company": None, "tier": LeadTier.LOW, "score": 40, "status": LeadStatus.LOST, "origin": LeadOrigin.MANUAL, "conversation_count": 1},
        {"name": "Felipe Martins", "email": "felipe@example.com", "phone": "(11) 55555-5555", "company": "Retail Chain", "tier": LeadTier.BRONZE, "score": 62, "status": LeadStatus.CONTACTED, "origin": LeadOrigin.WHATSAPP, "conversation_count": 2},
        {"name": "Camila Pereira", "email": "camila@example.com", "phone": "(11) 44444-6666", "company": "Healthcare", "tier": LeadTier.SILVER, "score": 76, "status": LeadStatus.QUALIFIED, "origin": LeadOrigin.WIDGET, "conversation_count": 4},
    ]
    
    for i, lead_data in enumerate(mock_leads_data, 1):
        lead_id = str(i)
        days_ago = i * 2
        created_time = now - timedelta(days=days_ago)
        
        lead = Lead(
            id=lead_id,
            name=lead_data["name"],
            email=lead_data["email"],
            phone=lead_data["phone"],
            company=lead_data.get("company"),
            tier=lead_data["tier"],
            score=lead_data["score"],
            status=lead_data["status"],
            origin=lead_data["origin"],
            conversation_count=lead_data["conversation_count"],
            created_at=created_time,
            updated_at=created_time
        )
        leads_db[lead_id] = lead


init_mock_data()


def get_all_conversations() -> List[Conversation]:
    return sorted(
        conversations_db.values(),
        key=lambda x: x.last_message_time or datetime.min,
        reverse=True
    )


def get_conversation(conversation_id: str) -> Conversation:
    return conversations_db.get(conversation_id)


def get_messages(conversation_id: str) -> List[Message]:
    return messages_db.get(conversation_id, [])


def add_message(conversation_id: str, message: Message) -> Message:
    if conversation_id not in messages_db:
        messages_db[conversation_id] = []
    
    messages_db[conversation_id].append(message)
    
    if conversation_id in conversations_db:
        conv = conversations_db[conversation_id]
        conv.last_message = message.content
        conv.last_message_time = message.timestamp
        if message.sender_type == MessageType.CUSTOMER:
            conv.unread_count += 1
    
    return message
