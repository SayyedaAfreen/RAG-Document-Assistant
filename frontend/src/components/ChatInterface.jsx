import React, { useState, useEffect } from 'react';
import axios from 'axios';

const ChatInterface = ({ documents }) => {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  // Fetch chat history on component mount
  useEffect(() => {
    const fetchChatHistory = async () => {
      try {
        const response = await axios.get('/api/chat-history');
        if (response.data.chat_history && response.data.chat_history.length > 0) {
          const historyMessages = [];
          response.data.chat_history.forEach(entry => {
            // Add user message
            historyMessages.push({
              role: 'user',
              content: entry.query
            });
            // Add assistant message
            historyMessages.push({
              role: 'assistant',
              content: entry.response,
              sources: entry.sources
            });
          });
          setMessages(historyMessages);
        }
      } catch (error) {
        console.error('Error fetching chat history:', error);
      }
    };

    fetchChatHistory();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!inputValue.trim()) return;
    
    // Add user message to chat
    const userMessage = { role: 'user', content: inputValue };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Send query to backend
      const response = await axios.post('/api/query', {
        query: inputValue
      });

      // Add AI response to chat
      const aiMessage = {
        role: 'assistant',
        content: response.data.answer,
        sources: response.data.sources
      };
      
      setMessages(prev => [...prev, aiMessage]);
    } catch (error) {
      console.error('Query error:', error);
      const errorMessage = {
        role: 'assistant',
        content: 'Sorry, I encountered an error processing your query. Please try again.',
        isError: true
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-[600px]">
      <div className="flex-1 overflow-y-auto mb-4 space-y-5 p-5 bg-gradient-to-br from-gray-100 to-gray-200 rounded-2xl shadow-inner">
        {messages.length === 0 ? (
          <div className="h-full flex flex-col items-center justify-center text-gray-600 p-6">
            <div className="w-20 h-20 mb-5 text-blue-500 animate-pulse">
              <svg className="w-full h-full" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.5" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z"></path>
              </svg>
            </div>
            <h3 className="text-2xl font-bold text-gray-800 mb-3">Ask me anything about your documents</h3>
            <p className="text-center mb-4 text-lg">I'm here to help you understand your PDF content</p>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3 w-full max-w-2xl">
              <div className="bg-white p-4 rounded-xl shadow-md border border-gray-200">
                <p className="font-semibold text-blue-600">Try asking:</p>
                <ul className="mt-2 space-y-1 text-sm">
                  <li>• "What is this document about?"</li>
                  <li>• "Summarize the key points"</li>
                </ul>
              </div>
              <div className="bg-white p-4 rounded-xl shadow-md border border-gray-200">
                <p className="font-semibold text-purple-600">Examples:</p>
                <ul className="mt-2 space-y-1 text-sm">
                  <li>• "Explain the main concepts"</li>
                  <li>• "Find specific information"</li>
                </ul>
              </div>
            </div>
          </div>
        ) : (
          messages.map((message, index) => (
            <div 
              key={index} 
              className={`p-5 rounded-3xl transition-all duration-300 shadow-lg ${
                message.role === 'user' 
                  ? 'bg-gradient-to-r from-blue-500 to-indigo-600 text-white ml-10 transform hover:scale-[1.02]' 
                  : 'bg-white mr-10 border border-gray-200 transform hover:scale-[1.01]'
              }`}
            >
              <div className="font-bold mb-3 flex items-center text-lg">
                {message.role === 'user' ? (
                  <>
                    <div className="w-8 h-8 rounded-full bg-white flex items-center justify-center mr-3">
                      <svg className="w-5 h-5 text-blue-500" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path>
                      </svg>
                    </div>
                    You
                  </>
                ) : (
                  <>
                    <div className="w-8 h-8 rounded-full bg-gradient-to-r from-purple-500 to-indigo-500 flex items-center justify-center mr-3">
                      <svg className="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path>
                      </svg>
                    </div>
                    Assistant
                  </>
                )}
              </div>
              <div className={`${message.role === 'user' ? 'text-white' : 'text-gray-800'} text-base leading-relaxed`}>
                {message.content}
              </div>
              
              {message.sources && message.sources.length > 0 && (
                <div className="mt-5 pt-4 border-t border-opacity-20 border-gray-300">
                  <div className="flex items-center mb-3">
                    <svg className="w-5 h-5 mr-2 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path>
                    </svg>
                    <div className="font-bold text-gray-700">Sources:</div>
                  </div>
                  <div className="space-y-4">
                    {message.sources.map((source, idx) => (
                      <div key={idx} className="bg-gray-50 p-4 rounded-xl border border-gray-200 hover:shadow-md transition-shadow">
                        <div className="flex items-center mb-3">
                          <svg className="w-5 h-5 text-blue-500 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
                          </svg>
                          <div className="font-bold text-gray-800 truncate">{source.document_name}</div>
                          <div className="ml-3 text-xs font-bold bg-gradient-to-r from-blue-100 to-indigo-100 text-blue-800 px-3 py-1 rounded-full">
                            Page {source.page_number}
                          </div>
                        </div>
                        <details className="group">
                          <summary className="cursor-pointer text-blue-600 font-medium flex items-center text-sm">
                            <svg className="w-4 h-4 mr-2 transform group-open:rotate-90 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 5l7 7-7 7"></path>
                            </svg>
                            View excerpt
                          </summary>
                          <div className="mt-3 p-3 bg-white rounded-lg text-sm border border-gray-200 max-h-32 overflow-y-auto shadow-inner">
                            {source.text}
                          </div>
                        </details>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          ))
        )}
        
        {isLoading && (
          <div className="p-5 rounded-3xl bg-white mr-10 shadow-lg border border-gray-200 animate-pulse">
            <div className="font-bold mb-3 flex items-center text-lg">
              <div className="w-8 h-8 rounded-full bg-gradient-to-r from-purple-500 to-indigo-500 flex items-center justify-center mr-3">
                <svg className="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path>
                </svg>
              </div>
              Assistant
            </div>
            <div className="flex items-center text-gray-800">
              <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-blue-600 mr-3"></div>
              <span className="font-medium">Thinking...</span>
            </div>
          </div>
        )}
      </div>
      
      <form onSubmit={handleSubmit} className="flex gap-3">
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder="Ask a question about your documents..."
          className="flex-1 p-4 border-2 border-gray-300 rounded-2xl focus:ring-4 focus:ring-blue-300 focus:border-blue-500 transition-all text-lg shadow-md"
          disabled={isLoading || documents.length === 0}
        />
        <button
          type="submit"
          disabled={isLoading || !inputValue.trim() || documents.length === 0}
          className={`py-4 px-6 rounded-2xl text-white font-bold text-lg flex items-center transition-all duration-300 transform hover:scale-105 ${
            isLoading || !inputValue.trim() || documents.length === 0
              ? 'bg-gray-400 cursor-not-allowed'
              : 'bg-gradient-to-r from-blue-600 to-indigo-700 hover:from-blue-700 hover:to-indigo-800 shadow-xl hover:shadow-2xl'
          }`}
        >
          <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 5l7 7-7 7M5 5l7 7-7 7"></path>
          </svg>
        </button>
      </form>
      
      {documents.length === 0 && (
        <div className="mt-4 p-4 rounded-2xl bg-gradient-to-r from-yellow-50 to-amber-50 text-yellow-800 border border-yellow-200 flex items-start shadow-md">
          <svg className="w-6 h-6 mr-3 mt-0.5 flex-shrink-0 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"></path>
          </svg>
          <div>
            <span className="font-bold">Please upload documents first</span>
            <p className="text-sm mt-1">You need to upload PDF documents before asking questions</p>
          </div>
        </div>
      )}
    </div>
  );
};

export default ChatInterface;