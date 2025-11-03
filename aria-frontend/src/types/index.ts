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

export type LeadTier = 'GOLD' | 'SILVER' | 'BRONZE' | 'LOW';
export type LeadStatus = 'NEW' | 'CONTACTED' | 'QUALIFIED' | 'CONVERTED' | 'LOST';
export type LeadOrigin = 'WIDGET' | 'TYPEFORM' | 'WHATSAPP' | 'MANUAL';

export interface Lead {
  id: string;
  name: string;
  email: string;
  phone: string;
  company?: string;
  tier: LeadTier;
  score: number;
  status: LeadStatus;
  origin: LeadOrigin;
  conversation_count: number;
  created_at: string;
  updated_at: string;
}

export interface LeadMetrics {
  total_leads: number;
  qualified_leads: number;
  conversions: number;
  conversations: number;
  leads_change: number;
  qualified_change: number;
  conversions_change: number;
  conversations_change: number;
}

export interface LeadStats {
  tier_distribution: Record<string, number>;
  origin_distribution: Record<string, number>;
  leads_over_time: Array<{ date: string; count: number }>;
}
