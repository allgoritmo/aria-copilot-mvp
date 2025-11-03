import { Lead, LeadMetrics, LeadStats } from '../types';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const api = {
  getConversations: async () => {
    const response = await fetch(`${API_URL}/api/conversations`);
    if (!response.ok) throw new Error('Failed to fetch conversations');
    return response.json();
  },

  getMessages: async (conversationId: string) => {
    const response = await fetch(`${API_URL}/api/conversations/${conversationId}/messages`);
    if (!response.ok) throw new Error('Failed to fetch messages');
    return response.json();
  },

  sendMessage: async (conversationId: string, content: string, senderName: string = 'Agente') => {
    const response = await fetch(`${API_URL}/api/conversations/${conversationId}/messages`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        content,
        sender_type: 'USER',
        sender_name: senderName,
      }),
    });
    if (!response.ok) throw new Error('Failed to send message');
    return response.json();
  },

  getAISuggestions: async (conversationId: string, messages: any[]) => {
    const response = await fetch(`${API_URL}/api/ai/suggestions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        conversation_id: conversationId,
        messages,
      }),
    });
    if (!response.ok) throw new Error('Failed to get AI suggestions');
    return response.json();
  },

  adjustTone: async (text: string, tone: string) => {
    const response = await fetch(`${API_URL}/api/ai/tone`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ text, tone }),
    });
    if (!response.ok) throw new Error('Failed to adjust tone');
    return response.json();
  },

  getProductSuggestions: async (conversationId: string, messages: any[]) => {
    const response = await fetch(`${API_URL}/api/ai/products`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        conversation_id: conversationId,
        messages,
      }),
    });
    if (!response.ok) throw new Error('Failed to get product suggestions');
    return response.json();
  },

  getLeads: async (params?: {
    tier?: string;
    status?: string;
    origin?: string;
    search?: string;
  }): Promise<Lead[]> => {
    const queryParams = new URLSearchParams();
    if (params?.tier) queryParams.append('tier', params.tier);
    if (params?.status) queryParams.append('status', params.status);
    if (params?.origin) queryParams.append('origin', params.origin);
    if (params?.search) queryParams.append('search', params.search);
    
    const response = await fetch(`${API_URL}/api/leads?${queryParams}`);
    if (!response.ok) throw new Error('Failed to fetch leads');
    return response.json();
  },

  getLeadMetrics: async (): Promise<LeadMetrics> => {
    const response = await fetch(`${API_URL}/api/leads/metrics`);
    if (!response.ok) throw new Error('Failed to fetch lead metrics');
    return response.json();
  },

  getLeadStats: async (): Promise<LeadStats> => {
    const response = await fetch(`${API_URL}/api/leads/stats`);
    if (!response.ok) throw new Error('Failed to fetch lead stats');
    return response.json();
  },
};
