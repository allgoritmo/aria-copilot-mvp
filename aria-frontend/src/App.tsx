import { useState, useEffect } from 'react';
import './App.css';
import ConversationList from './components/ConversationList';
import ChatInterface from './components/ChatInterface';
import AICopilotPanel from './components/AICopilotPanel';
import { Conversation, Message } from './types';
import { api } from './lib/api';
import { Sparkles } from 'lucide-react';

function App() {
  const [conversations, setConversations] = useState<Conversation[]>([]);
  const [selectedConversationId, setSelectedConversationId] = useState<string | null>(null);
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadConversations();
  }, []);

  useEffect(() => {
    if (selectedConversationId) {
      loadMessages(selectedConversationId);
    }
  }, [selectedConversationId]);

  const loadConversations = async () => {
    try {
      const data = await api.getConversations();
      setConversations(data);
      if (data.length > 0 && !selectedConversationId) {
        setSelectedConversationId(data[0].id);
      }
    } catch (error) {
      console.error('Error loading conversations:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadMessages = async (conversationId: string) => {
    try {
      const data = await api.getMessages(conversationId);
      setMessages(data);
    } catch (error) {
      console.error('Error loading messages:', error);
    }
  };

  const handleSendMessage = async (content: string) => {
    if (!selectedConversationId) return;

    try {
      await api.sendMessage(selectedConversationId, content);
      await loadMessages(selectedConversationId);
    } catch (error) {
      console.error('Error sending message:', error);
    }
  };

  const handleSuggestionClick = (text: string) => {
    const inputElement = document.querySelector('input[type="text"]') as HTMLInputElement;
    if (inputElement) {
      inputElement.value = text;
      inputElement.focus();
    }
  };

  const selectedConversation = conversations.find((c) => c.id === selectedConversationId);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen bg-gray-50">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500 mx-auto"></div>
          <p className="mt-4 text-gray-600">Carregando...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="flex flex-col h-screen bg-gray-50">
      <header className="bg-gradient-to-r from-blue-600 to-blue-700 text-white p-4 shadow-lg">
        <div className="flex items-center gap-3">
          <Sparkles className="w-8 h-8" />
          <div>
            <h1 className="text-2xl font-bold">Aria AI Copilot</h1>
            <p className="text-sm text-blue-100">Assistente de Vendas Inteligente</p>
          </div>
        </div>
      </header>

      <div className="flex-1 flex overflow-hidden">
        <div className="w-80 flex-shrink-0">
          <ConversationList
            conversations={conversations}
            selectedId={selectedConversationId}
            onSelect={setSelectedConversationId}
          />
        </div>

        <div className="flex-1">
          {selectedConversation ? (
            <ChatInterface
              conversationId={selectedConversation.id}
              customerName={selectedConversation.customer_name}
              messages={messages}
              onSendMessage={handleSendMessage}
              onMessageUpdate={() => loadMessages(selectedConversation.id)}
            />
          ) : (
            <div className="flex items-center justify-center h-full">
              <p className="text-gray-500">Selecione uma conversa para começar</p>
            </div>
          )}
        </div>

        <div className="w-96 flex-shrink-0">
          {selectedConversationId && (
            <AICopilotPanel
              conversationId={selectedConversationId}
              messages={messages}
              onSuggestionClick={handleSuggestionClick}
            />
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
