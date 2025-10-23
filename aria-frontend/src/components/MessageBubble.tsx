import { Message } from '../types';
import { User, Bot } from 'lucide-react';

interface MessageBubbleProps {
  message: Message;
}

export default function MessageBubble({ message }: MessageBubbleProps) {
  const isAgent = message.sender_type === 'USER';
  const isBot = message.sender_type === 'BOT';

  const formatTime = (timestamp: string) => {
    const date = new Date(timestamp);
    return date.toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' });
  };

  if (isBot) {
    return (
      <div className="flex justify-center my-4">
        <div className="bg-gray-100 rounded-lg p-3 max-w-md flex items-center gap-2">
          <Bot className="w-4 h-4 text-gray-600" />
          <p className="text-sm text-gray-700">{message.content}</p>
        </div>
      </div>
    );
  }

  return (
    <div className={`flex ${isAgent ? 'justify-end' : 'justify-start'} mb-4`}>
      <div className={`flex ${isAgent ? 'flex-row-reverse' : 'flex-row'} items-end gap-2 max-w-2xl`}>
        <div className={`w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 ${
          isAgent ? 'bg-blue-500' : 'bg-gray-300'
        }`}>
          <User className="w-4 h-4 text-white" />
        </div>
        <div>
          <div className={`rounded-lg p-3 ${
            isAgent ? 'bg-blue-500 text-white' : 'bg-gray-100 text-gray-900'
          }`}>
            <p className="text-sm font-medium mb-1">{message.sender_name}</p>
            <p className="text-sm">{message.content}</p>
          </div>
          <p className={`text-xs text-gray-400 mt-1 ${isAgent ? 'text-right' : 'text-left'}`}>
            {formatTime(message.timestamp)}
          </p>
        </div>
      </div>
    </div>
  );
}
