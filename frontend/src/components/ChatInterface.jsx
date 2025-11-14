import React, { useState, useEffect } from 'react';
import axios from 'axios';

const ChatInterface = ({ documents }) => {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [favorites, setFavorites] = useState(new Set());

  // Fetch user's favorite queries on component mount
  useEffect(() => {
    const fetchFavorites = async () => {
      try {
        const response = await axios.get('/api/favorites');
        const favoriteQueries = new Set(response.data.favorites.map(fav => fav.query));
        setFavorites(favoriteQueries);
      } catch (error) {
        console.error('Error fetching favorites:', error);
      }
    };

    fetchFavorites();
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
      // Send query to backend with timeout
      const response = await axios.post('/api/query', {
        query: inputValue
      }, {
        timeout: 120000 // 2 minutes timeout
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

  // Function to handle predefined questions
  const handlePredefinedQuestion = async (question) => {
    // Set the question in the input field
    setInputValue(question);
    
    // Automatically submit the question
    const fakeEvent = { preventDefault: () => {} };
    await handleSubmit(fakeEvent);
  };

  // Toggle favorite status of a query
  const toggleFavorite = async (query) => {
    try {
      if (favorites.has(query)) {
        // Remove from favorites
        await axios.post('/api/favorites/remove', { query });
        setFavorites(prev => {
          const newFavorites = new Set(prev);
          newFavorites.delete(query);
          return newFavorites;
        });
      } else {
        // Add to favorites
        await axios.post('/api/favorites/add', { query });
        setFavorites(prev => new Set(prev).add(query));
      }
    } catch (error) {
      console.error('Error toggling favorite:', error);
    }
  };

  return (
    <div className="flex flex-col h-full max-w-3xl mx-auto w-full">
      {/* Messages container */}
      <div className="flex-1 overflow-y-auto mb-6 space-y-6 px-2">
        {messages.length === 0 ? (
          <div className="h-full flex flex-col items-center justify-center text-gray-600 py-12">
            <div className="w-16 h-16 mb-6 text-gray-400">
              <svg className="w-full h-full" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.5" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z"></path>
              </svg>
            </div>
            <h3 className="text-xl font-semibold text-gray-900 mb-3">Ask me anything about your documents</h3>
            <p className="text-center mb-6 text-gray-600">I'm here to help you understand your PDF content</p>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 w-full max-w-2xl">
              <div className="bg-gray-50 p-4 rounded-lg border border-gray-200">
                <p className="font-medium text-gray-900 mb-2">Try asking:</p>
                <ul className="space-y-1 text-sm text-gray-600">
                  <li>
                    <button 
                      onClick={() => handlePredefinedQuestion("What is this document about?")}
                      className="text-left hover:text-blue-600 hover:underline cursor-pointer w-full"
                    >
                      • "What is this document about?"
                    </button>
                  </li>
                  <li>
                    <button 
                      onClick={() => handlePredefinedQuestion("Summarize the key points")}
                      className="text-left hover:text-blue-600 hover:underline cursor-pointer w-full"
                    >
                      • "Summarize the key points"
                    </button>
                  </li>
                </ul>
              </div>
              <div className="bg-gray-50 p-4 rounded-lg border border-gray-200">
                <p className="font-medium text-gray-900 mb-2">Examples:</p>
                <ul className="space-y-1 text-sm text-gray-600">
                  <li>
                    <button 
                      onClick={() => handlePredefinedQuestion("Explain the main concepts")}
                      className="text-left hover:text-blue-600 hover:underline cursor-pointer w-full"
                    >
                      • "Explain the main concepts"
                    </button>
                  </li>
                  <li>
                    <button 
                      onClick={() => handlePredefinedQuestion("Find specific information")}
                      className="text-left hover:text-blue-600 hover:underline cursor-pointer w-full"
                    >
                      • "Find specific information"
                    </button>
                  </li>
                </ul>
              </div>
            </div>
          </div>
        ) : (
          <div className="space-y-6">
            {messages.map((message, index) => (
              <div 
                key={index} 
                className={`p-4 rounded-lg ${
                  message.role === 'user' 
                    ? 'bg-gray-100 ml-8' 
                    : 'bg-white border border-gray-200 mr-8'
                }`}
              >
                <div className="font-medium mb-2 flex items-center">
                  {message.role === 'user' ? (
                    <>
                      <div className="w-6 h-6 rounded-full bg-gray-300 flex items-center justify-center mr-3">
                        <svg className="w-4 h-4 text-gray-600" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path>
                        </svg>
                      </div>
                      You
                    </>
                  ) : (
                    <>
                      <div className="w-6 h-6 rounded-full bg-blue-100 flex items-center justify-center mr-3">
                        <svg className="w-4 h-4 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path>
                        </svg>
                      </div>
                      Assistant
                    </>
                  )}
                  {/* Favorite button for user messages */}
                  {message.role === 'user' && (
                    <button
                      onClick={() => toggleFavorite(message.content)}
                      className="ml-auto"
                      title={favorites.has(message.content) ? "Remove from favorites" : "Add to favorites"}
                    >
                      <svg 
                        className={`w-4 h-4 flex-shrink-0 ${favorites.has(message.content) ? 'text-yellow-500 fill-current' : 'text-gray-400 hover:text-yellow-500'}`} 
                        fill={favorites.has(message.content) ? "currentColor" : "none"} 
                        stroke="currentColor" 
                        viewBox="0 0 24 24" 
                        xmlns="http://www.w3.org/2000/svg"
                      >
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z"></path>
                      </svg>
                    </button>
                  )}
                </div>
                <div className={`${message.role === 'user' ? 'text-gray-800' : 'text-gray-800'} text-base leading-relaxed`}>
                  {message.content}
                </div>
                
                {message.sources && message.sources.length > 0 && (
                  <div className="mt-4 pt-3 border-t border-gray-200">
                    <div className="flex items-center mb-2">
                      <svg className="w-4 h-4 mr-2 text-gray-500" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path>
                      </svg>
                      <div className="font-medium text-gray-900 text-sm">Sources:</div>
                    </div>
                    <div className="space-y-2">
                      {message.sources.map((source, idx) => (
                        <div key={idx} className="bg-gray-50 p-3 rounded border border-gray-200">
                          <div className="flex items-center mb-1">
                            <svg className="w-4 h-4 text-gray-500 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
                            </svg>
                            <div className="font-medium text-gray-900 truncate text-sm">{source.document_name}</div>
                            <div className="ml-2 text-xs font-medium bg-gray-200 text-gray-700 px-2 py-0.5 rounded-full">
                              Page {source.page_number}
                            </div>
                          </div>
                          <details className="group">
                            <summary className="cursor-pointer text-blue-600 font-medium flex items-center text-xs">
                              <svg className="w-3 h-3 mr-1 transform group-open:rotate-90 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 5l7 7-7 7"></path>
                              </svg>
                              View excerpt
                            </summary>
                            <div className="mt-2 p-2 bg-white rounded text-xs border border-gray-200 max-h-20 overflow-y-auto">
                              {source.text}
                            </div>
                          </details>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}
        
        {isLoading && (
          <div className="p-4 rounded-lg bg-white border border-gray-200 mr-8">
            <div className="font-medium mb-2 flex items-center">
              <div className="w-6 h-6 rounded-full bg-blue-100 flex items-center justify-center mr-3">
                <svg className="w-4 h-4 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path>
                </svg>
              </div>
              Assistant
            </div>
            <div className="flex items-center text-gray-800">
              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-blue-600 mr-3"></div>
              <span className="font-medium">Thinking... (Gemini is generating a response)</span>
            </div>
            <div className="mt-2 text-xs text-gray-500">
              This may take a few seconds for complex queries
            </div>
          </div>
        )}
      </div>
      
      {/* Input form */}
      <form onSubmit={handleSubmit} className="flex gap-2 px-2 pb-4">
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder="Ask a question about your documents..."
          className="flex-1 p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all text-base"
          disabled={isLoading || documents.length === 0}
        />
        <button
          type="submit"
          disabled={isLoading || !inputValue.trim() || documents.length === 0}
          className={`py-3 px-4 rounded-lg font-medium flex items-center ${
            isLoading || !inputValue.trim() || documents.length === 0
              ? 'bg-gray-200 text-gray-400 cursor-not-allowed'
              : 'bg-blue-600 text-white hover:bg-blue-700'
          }`}
        >
          <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 5l7 7-7 7M5 5l7 7-7 7"></path>
          </svg>
        </button>
      </form>
      
      {/* Document upload reminder */}
      {documents.length === 0 && (
        <div className="mx-2 mb-4 p-3 rounded-lg bg-yellow-50 text-yellow-800 border border-yellow-200 flex items-start">
          <svg className="w-5 h-5 mr-2 mt-0.5 flex-shrink-0 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"></path>
          </svg>
          <div>
            <span className="font-medium">Please upload documents first</span>
            <p className="text-xs mt-1">You need to upload PDF documents before asking questions</p>
          </div>
        </div>
      )}
    </div>
  );
};

export default ChatInterface;