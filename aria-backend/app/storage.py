from typing import Dict, List
from datetime import datetime, timedelta
from app.models import Conversation, Message, ConversationStatus, MessageType
import random


conversations_db: Dict[str, Conversation] = {}
messages_db: Dict[str, List[Message]] = {}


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
