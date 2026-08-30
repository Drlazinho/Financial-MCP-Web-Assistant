"use client";

import React, { useState, useRef, useEffect } from 'react';
import { DynamicRenderer } from '../components/DynamicRenderer';
import { Send, Wallet, Loader2 } from 'lucide-react';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  payload?: any;
}

export default function ChatPage() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 'welcome',
      role: 'assistant',
      content: 'Bem-vindo(a) ao seu Assistente Financeiro Pessoal.\nPosso ajudar você a gerenciar sua carteira, atualizar posições ou calcular rebalanceamentos de aportes. O que faremos hoje?'
    }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const endOfMessagesRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    endOfMessagesRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const sendMessage = async () => {
    if (!input.trim() || isLoading) return;
    
    const userMsg: Message = { id: Date.now().toString(), role: 'user', content: input };
    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setIsLoading(true);

    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8080';
      const res = await fetch(`${apiUrl}/api/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: userMsg.content, session_id: 'user_123' })
      });
      
      const data = await res.json();
      
      const asstMsg: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: data.content,
        payload: data.payload 
      };
      
      setMessages(prev => [...prev, asstMsg]);
    } catch (error) {
      setMessages(prev => [...prev, {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: 'Não foi possível conectar ao orquestrador backend. Verifique se o servidor está rodando na porta 8080.'
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-slate-50 font-sans">
      <header className="bg-slate-900 text-white p-4 shadow-md flex items-center gap-3 z-10 relative">
        <Wallet className="w-7 h-7 text-emerald-400" />
        <div>
          <h1 className="text-xl font-bold tracking-tight">Financial MCP Assistant</h1>
          <p className="text-xs text-slate-400">Powered by Agentic LLM & FastMCP</p>
        </div>
      </header>

      <main className="flex-1 overflow-y-auto p-4 md:p-6 lg:p-8 w-full">
        <div className="max-w-4xl mx-auto flex flex-col gap-6">
          {messages.map(msg => (
            <div key={msg.id} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div className={`max-w-[90%] md:max-w-[80%] rounded-2xl p-5 shadow-sm 
                ${msg.role === 'user' 
                  ? 'bg-emerald-600 text-white rounded-br-none' 
                  : 'bg-white border border-slate-200 text-slate-800 rounded-bl-none'
                }`}>
                {msg.content && <p className="whitespace-pre-wrap leading-relaxed">{msg.content}</p>}
                
                {msg.payload && (
                  <div className="mt-4">
                    <DynamicRenderer payload={msg.payload} />
                  </div>
                )}
              </div>
            </div>
          ))}
          
          {isLoading && (
            <div className="flex justify-start">
              <div className="bg-white border border-slate-200 text-slate-500 shadow-sm rounded-2xl rounded-bl-none p-5 flex items-center gap-3">
                <Loader2 className="w-5 h-5 animate-spin text-emerald-500" />
                <span className="font-medium">Processando requisição financeira...</span>
              </div>
            </div>
          )}
          <div ref={endOfMessagesRef} />
        </div>
      </main>

      <footer className="bg-white border-t border-slate-200 p-4 shadow-[0_-4px_6px_-1px_rgba(0,0,0,0.05)] z-10 relative">
        <div className="max-w-4xl mx-auto flex gap-3">
          <input
            type="text"
            className="flex-1 border border-slate-300 rounded-full px-6 py-4 focus:outline-none focus:ring-2 focus:ring-emerald-500/50 focus:border-emerald-500 shadow-inner text-slate-800 transition-all placeholder:text-slate-400"
            placeholder="Ex: Adicionar 100 cotas de VALE3 a R$ 62,50 com alvo de 15%..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && sendMessage()}
            disabled={isLoading}
          />
          <button
            onClick={sendMessage}
            disabled={isLoading || !input.trim()}
            className="bg-emerald-600 text-white p-4 rounded-full hover:bg-emerald-700 disabled:opacity-50 disabled:hover:bg-emerald-600 transition-colors shadow-md flex items-center justify-center"
          >
            <Send className="w-6 h-6" />
          </button>
        </div>
      </footer>
    </div>
  );
}
