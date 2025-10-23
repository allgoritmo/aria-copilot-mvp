import random
from typing import List, Dict
from app.models import Message, AISuggestion, Product


RESPONSE_TEMPLATES = {
    "greeting": [
        "Olá! Como posso ajudá-lo hoje?",
        "Oi! É um prazer atendê-lo. Em que posso ajudar?",
        "Bem-vindo! Estou aqui para ajudar no que precisar."
    ],
    "product_inquiry": [
        "Temos várias opções excelentes que podem atender suas necessidades. Posso apresentar algumas?",
        "Com certeza! Vou mostrar as melhores opções para você.",
        "Ótima escolha! Deixe-me apresentar nossos produtos em destaque."
    ],
    "appointment": [
        "Claro! Posso agendar para você. Qual seria o melhor dia e horário?",
        "Sem problemas! Temos disponibilidade nos próximos dias. Qual período prefere?",
        "Perfeito! Vou verificar os horários disponíveis para você."
    ],
    "pricing": [
        "Nossos preços são competitivos e temos condições especiais de pagamento.",
        "Temos ótimas condições! Posso detalhar os valores e formas de pagamento?",
        "Os valores variam conforme o modelo. Posso apresentar uma proposta personalizada?"
    ],
    "closing": [
        "Foi um prazer atendê-lo! Estou à disposição para qualquer dúvida.",
        "Obrigado pelo contato! Fico feliz em ter ajudado.",
        "Qualquer coisa, é só chamar. Tenha um ótimo dia!"
    ]
}


PRODUCTS = [
    Product(
        id="p1",
        name="Notebook Dell Inspiron 15",
        price=3499.00,
        description="Intel Core i7, 16GB RAM, 512GB SSD",
        category="Notebooks"
    ),
    Product(
        id="p2",
        name="Notebook Lenovo IdeaPad",
        price=4299.00,
        description="AMD Ryzen 7, 16GB RAM, 1TB SSD, Placa de vídeo dedicada",
        category="Notebooks"
    ),
    Product(
        id="p3",
        name="MacBook Air M2",
        price=8999.00,
        description="Chip M2, 8GB RAM, 256GB SSD",
        category="Notebooks"
    ),
]


def get_context_from_messages(messages: List[Message]) -> str:
    if not messages:
        return "general"
    
    last_message = messages[-1].content.lower()
    
    if any(word in last_message for word in ["olá", "oi", "bom dia", "boa tarde", "boa noite"]):
        return "greeting"
    elif any(word in last_message for word in ["produto", "notebook", "comprar", "preço", "valor"]):
        return "product_inquiry"
    elif any(word in last_message for word in ["agendar", "visita", "horário", "marcar"]):
        return "appointment"
    elif any(word in last_message for word in ["quanto", "custo", "preço", "valor", "pagar"]):
        return "pricing"
    elif any(word in last_message for word in ["obrigad", "valeu", "tchau", "até"]):
        return "closing"
    else:
        return "general"


def generate_response_suggestions(messages: List[Message]) -> AISuggestion:
    context = get_context_from_messages(messages)
    
    if context in RESPONSE_TEMPLATES:
        suggestions = RESPONSE_TEMPLATES[context]
    else:
        suggestions = [
            "Entendo. Posso ajudar com mais alguma coisa?",
            "Certo! Há mais alguma informação que você gostaria de saber?",
            "Perfeito! Estou à disposição para esclarecer qualquer dúvida."
        ]
    
    return AISuggestion(
        type="response_suggestions",
        suggestions=suggestions,
        confidence=0.85
    )


def adjust_tone(text: str, tone: str) -> AISuggestion:
    suggestions = []
    
    if tone == "formal":
        formal_version = text.replace("você", "o senhor/a senhora")
        formal_version = formal_version.replace("Oi", "Prezado cliente")
        suggestions.append(formal_version)
        suggestions.append(f"Prezado cliente, {text.lower()}")
    elif tone == "casual":
        casual_version = text.replace("Prezado", "Olá")
        casual_version = casual_version.replace("senhor", "você")
        suggestions.append(casual_version)
        suggestions.append(f"Opa! {text}")
    elif tone == "empathetic":
        suggestions.append(f"Entendo sua situação. {text}")
        suggestions.append(f"Fico feliz em ajudar! {text}")
    
    if not suggestions:
        suggestions = [text]
    
    return AISuggestion(
        type="tone_adjustment",
        suggestions=suggestions[:3],
        confidence=0.75
    )


def suggest_products(messages: List[Message]) -> List[Product]:
    if not messages:
        return PRODUCTS[:2]
    
    conversation_text = " ".join([m.content.lower() for m in messages])
    
    relevant_products = []
    for product in PRODUCTS:
        if any(keyword in conversation_text for keyword in ["notebook", "computador", "laptop", "design"]):
            relevant_products.append(product)
    
    if not relevant_products:
        relevant_products = PRODUCTS[:2]
    
    return relevant_products[:3]


def correct_grammar(text: str) -> AISuggestion:
    corrections = []
    corrected_text = text
    
    common_errors = {
        "vc": "você",
        "tb": "também",
        "pq": "porque",
        "obg": "obrigado",
        "blz": "beleza",
    }
    
    for error, correction in common_errors.items():
        if error in text.lower():
            corrected_text = corrected_text.replace(error, correction)
            corrections.append(f"{error} → {correction}")
    
    return AISuggestion(
        type="grammar_correction",
        suggestions=[corrected_text] if corrections else [text],
        confidence=0.90
    )
