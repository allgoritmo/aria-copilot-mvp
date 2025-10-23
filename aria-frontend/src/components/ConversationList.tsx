import { Conversation } from '../types';
import { MessageCircle } from 'lucide-react';
import { Badge } from '@/components/ui/badge';

interface ConversationListProps {
  conversations: Conversation[];
  selectedId: string | null;
  onSelect: (id: string) => void;
}

export default function ConversationList({ conversations, selectedId, onSelect }: ConversationListProps) {
  const getStatusColor = (status: string) => {
    switch (status) {
      case 'WAITING':
        return 'bg-yellow-500';
      case 'IN_PROGRESS':
        return 'bg-green-500';
      case 'RESOLVED':
        return 'bg-gray-400';
      default:
        return 'bg-gray-400';
    }
  };

  const getStatusText = (status: string) => {
    switch (status) {
      case 'WAITING':
        return 'Aguardando';
      case 'IN_PROGRESS':
        return 'Em Andamento';
      case 'RESOLVED':
        return 'Resolvido';
      default:
        return status;
    }
  };

  const formatTime = (timestamp?: string) => {
    if (!timestamp) return '';
    const date = new Date(timestamp);
    const now = new Date();
    const diffMs = now.getTime() - date.getTime();
    const diffMins = Math.floor(diffMs / 60000);
    const diffHours = Math.floor(diffMs / 3600000);
    const diffDays = Math.floor(diffMs / 86400000);

    if (diffMins < 60) {
      return `há ${diffMins} min`;
    } else if (diffHours < 24) {
      return `há ${diffHours}h`;
    } else {
      return `há ${diffDays}d`;
    }
  };

  return (
    <div className="h-full border-r border-gray-200 bg-white overflow-y-auto">
      <div className="p-4 border-b border-gray-200">
        <h2 className="text-lg font-semibold text-gray-900">Conversas</h2>
      </div>
      <div className="divide-y divide-gray-200">
        {conversations.map((conversation) => (
          <div
            key={conversation.id}
            onClick={() => onSelect(conversation.id)}
            className={`p-4 cursor-pointer hover:bg-gray-50 transition-colors ${
              selectedId === conversation.id ? 'bg-blue-50 border-l-4 border-blue-500' : ''
            }`}
          >
            <div className="flex items-start justify-between mb-2">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 rounded-full bg-blue-100 flex items-center justify-center">
                  <MessageCircle className="w-5 h-5 text-blue-600" />
                </div>
                <div>
                  <h3 className="font-medium text-gray-900">{conversation.customer_name}</h3>
                  <p className="text-sm text-gray-500">{conversation.customer_phone}</p>
                </div>
              </div>
              {conversation.unread_count > 0 && (
                <Badge className="bg-blue-500">{conversation.unread_count}</Badge>
              )}
            </div>
            <p className="text-sm text-gray-600 truncate mb-2">{conversation.last_message}</p>
            <div className="flex items-center justify-between">
              <Badge className={getStatusColor(conversation.status)}>
                {getStatusText(conversation.status)}
              </Badge>
              <span className="text-xs text-gray-400">{formatTime(conversation.last_message_time)}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
