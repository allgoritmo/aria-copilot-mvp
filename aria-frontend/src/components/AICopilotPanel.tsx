import { useState, useEffect } from 'react';
import { AISuggestion, Product, Message } from '../types';
import { Sparkles, Zap, Package } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { api } from '../lib/api';

interface AICopilotPanelProps {
  conversationId: string;
  messages: Message[];
  onSuggestionClick: (text: string) => void;
}

export default function AICopilotPanel({ conversationId, messages, onSuggestionClick }: AICopilotPanelProps) {
  const [suggestions, setSuggestions] = useState<AISuggestion | null>(null);
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (messages.length > 0) {
      loadSuggestions();
    }
  }, [messages]);

  const loadSuggestions = async () => {
    setLoading(true);
    try {
      const [aiSuggestions, productSuggestions] = await Promise.all([
        api.getAISuggestions(conversationId, messages),
        api.getProductSuggestions(conversationId, messages),
      ]);
      setSuggestions(aiSuggestions);
      setProducts(productSuggestions);
    } catch (error) {
      console.error('Error loading suggestions:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleToneAdjustment = async (tone: string) => {
    if (messages.length > 0) {
      const lastMessage = messages[messages.length - 1];
      if (lastMessage.sender_type === 'USER') {
        try {
          const result = await api.adjustTone(lastMessage.content, tone);
          if (result.suggestions.length > 0) {
            onSuggestionClick(result.suggestions[0]);
          }
        } catch (error) {
          console.error('Error adjusting tone:', error);
        }
      }
    }
  };

  return (
    <div className="h-full border-l border-gray-200 bg-white overflow-y-auto">
      <div className="p-4 border-b border-gray-200 bg-gradient-to-r from-blue-500 to-blue-600">
        <div className="flex items-center gap-2 text-white">
          <Sparkles className="w-5 h-5" />
          <h2 className="text-lg font-semibold">AI Copilot</h2>
        </div>
        <p className="text-sm text-blue-100 mt-1">Sugestões inteligentes em tempo real</p>
      </div>

      {loading && (
        <div className="p-4 text-center">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500 mx-auto"></div>
          <p className="text-sm text-gray-500 mt-2">Analisando conversa...</p>
        </div>
      )}

      <div className="p-4 space-y-6">
        <div>
          <div className="flex items-center gap-2 mb-3">
            <Sparkles className="w-4 h-4 text-blue-500" />
            <h3 className="font-semibold text-gray-900">Sugestões de Resposta</h3>
          </div>
          <div className="space-y-2">
            {suggestions?.suggestions.map((suggestion, index) => (
              <button
                key={index}
                onClick={() => onSuggestionClick(suggestion)}
                className="w-full p-3 text-left text-sm bg-blue-50 hover:bg-blue-100 rounded-lg transition-colors border border-blue-200"
              >
                {suggestion}
              </button>
            ))}
          </div>
        </div>

        <div>
          <div className="flex items-center gap-2 mb-3">
            <Zap className="w-4 h-4 text-green-500" />
            <h3 className="font-semibold text-gray-900">Ajustar Tom</h3>
          </div>
          <div className="flex flex-wrap gap-2">
            <Button
              variant="outline"
              size="sm"
              onClick={() => handleToneAdjustment('formal')}
              className="text-xs"
            >
              Mais Formal
            </Button>
            <Button
              variant="outline"
              size="sm"
              onClick={() => handleToneAdjustment('casual')}
              className="text-xs"
            >
              Mais Casual
            </Button>
            <Button
              variant="outline"
              size="sm"
              onClick={() => handleToneAdjustment('empathetic')}
              className="text-xs"
            >
              Mais Empático
            </Button>
          </div>
        </div>

        {products.length > 0 && (
          <div>
            <div className="flex items-center gap-2 mb-3">
              <Package className="w-4 h-4 text-green-500" />
              <h3 className="font-semibold text-gray-900">Produtos Recomendados</h3>
            </div>
            <div className="space-y-3">
              {products.map((product) => (
                <div
                  key={product.id}
                  className="p-3 bg-green-50 rounded-lg border border-green-200"
                >
                  <h4 className="font-medium text-gray-900 text-sm">{product.name}</h4>
                  <p className="text-xs text-gray-600 mt-1">{product.description}</p>
                  <div className="flex items-center justify-between mt-2">
                    <span className="text-lg font-bold text-green-600">
                      R$ {product.price.toFixed(2)}
                    </span>
                    <Button
                      size="sm"
                      onClick={() => onSuggestionClick(`Recomendo o ${product.name} por R$ ${product.price.toFixed(2)}`)}
                      className="bg-green-500 hover:bg-green-600 text-xs"
                    >
                      Sugerir
                    </Button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
