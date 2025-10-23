export interface Conversation {
  id: string;
  customer_name: string;
  customer_phone: string;
  status: 'WAITING' | 'IN_PROGRESS' | 'RESOLVED';
  last_message?: string;
  last_message_time?: string;
  unread_count: number;
}

export interface Message {
  id: string;
  conversation_id: string;
  sender_type: 'USER' | 'CUSTOMER' | 'BOT';
  sender_name: string;
  content: string;
  timestamp: string;
}

export interface AISuggestion {
  type: string;
  suggestions: string[];
  confidence: number;
}

export interface Product {
  id: string;
  name: string;
  price: number;
  description: string;
  category: string;
}
