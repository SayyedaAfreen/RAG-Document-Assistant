import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import axios from 'axios';
import Login from './auth/Login';
import Signup from './auth/Signup';
import Dashboard from './auth/Dashboard';
import FileUpload from './components/FileUpload';
import ChatInterface from './components/ChatInterface';

function App() {
  const [user, setUser] = useState(null);
  const [documents, setDocuments] = useState([]);
  const [loading, setLoading] = useState(true);

  // Check if user is already authenticated
  useEffect(() => {
    const checkAuthStatus = async () => {
      try {
        const response = await axios.get('/api/auth/status');
        if (response.data.isAuthenticated) {
          setUser(response.data.user);
        }
      } catch (error) {
        console.error('Error checking auth status:', error);
      } finally {
        setLoading(false);
      }
    };

    checkAuthStatus();
  }, []);

  const handleLogin = (userData) => {
    setUser(userData);
  };

  const handleLogout = () => {
    setUser(null);
    setDocuments([]);
  };

  const handleDocumentsUploaded = (uploadedDocuments) => {
    setDocuments(uploadedDocuments);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-100 via-indigo-50 to-purple-100 flex items-center justify-center">
        <div className="text-center bg-white p-8 rounded-3xl shadow-xl">
          <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-b-4 border-blue-600 mx-auto"></div>
          <p className="mt-6 text-xl font-semibold text-gray-700">Loading RAG Assistant...</p>
        </div>
      </div>
    );
  }

  return (
    <Router>
      <div className="App">
        <Routes>
          {/* Public routes */}
          <Route path="/login" element={user ? <Navigate to="/dashboard" /> : <Login onLogin={handleLogin} />} />
          <Route path="/signup" element={user ? <Navigate to="/dashboard" /> : <Signup onLogin={handleLogin} />} />
          
          {/* Protected routes */}
          <Route path="/dashboard" element={user ? <Dashboard user={user} onLogout={handleLogout} /> : <Navigate to="/login" />} />
          <Route path="/upload" element={user ? (
            <div className="min-h-screen bg-gradient-to-br from-blue-100 via-indigo-50 to-purple-100">
              <header className="bg-white/80 backdrop-blur-sm shadow-lg">
                <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8 flex items-center justify-between">
                  <h1 className="text-4xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-purple-600">
                    Document Upload
                  </h1>
                  <button
                    onClick={handleLogout}
                    className="flex items-center text-lg font-medium text-gray-700 hover:text-blue-600 transition-colors bg-white/70 backdrop-blur-sm px-4 py-2 rounded-full shadow-md hover:shadow-lg"
                  >
                    <svg className="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path>
                    </svg>
                    Logout
                  </button>
                </div>
              </header>
              <main>
                <div className="max-w-7xl mx-auto py-8 sm:px-6 lg:px-8">
                  <div className="px-4 py-6 sm:px-0">
                    <div className="bg-white/90 backdrop-blur-sm rounded-3xl shadow-2xl p-8">
                      <FileUpload onDocumentsUploaded={handleDocumentsUploaded} />
                      {documents.length > 0 && (
                        <div className="mt-8">
                          <div className="flex items-center mb-5">
                            <div className="w-10 h-10 rounded-full bg-gradient-to-r from-green-400 to-emerald-500 flex items-center justify-center mr-4">
                              <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
                              </svg>
                            </div>
                            <h3 className="text-2xl font-bold text-gray-800">Uploaded Documents</h3>
                          </div>
                          <div className="bg-gradient-to-r from-gray-50 to-gray-100 rounded-2xl p-5 max-h-52 overflow-y-auto shadow-inner">
                            <ul className="space-y-3">
                              {documents.map((doc, index) => (
                                <li key={index} className="flex items-center p-3 bg-white rounded-xl shadow-sm border border-gray-200 hover:shadow-md transition-shadow">
                                  <svg className="w-5 h-5 text-blue-500 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
                                  </svg>
                                  <span className="font-medium text-gray-700 truncate">{doc.name}</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              </main>
            </div>
          ) : <Navigate to="/login" />} />
          <Route path="/chat" element={user ? (
            <div className="min-h-screen bg-gradient-to-br from-blue-100 via-indigo-50 to-purple-100">
              <header className="bg-white/80 backdrop-blur-sm shadow-lg">
                <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8 flex items-center justify-between">
                  <h1 className="text-4xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-purple-600">
                    Chat Assistant
                  </h1>
                  <button
                    onClick={handleLogout}
                    className="flex items-center text-lg font-medium text-gray-700 hover:text-blue-600 transition-colors bg-white/70 backdrop-blur-sm px-4 py-2 rounded-full shadow-md hover:shadow-lg"
                  >
                    <svg className="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path>
                    </svg>
                    Logout
                  </button>
                </div>
              </header>
              <main>
                <div className="max-w-7xl mx-auto py-8 sm:px-6 lg:px-8">
                  <div className="px-4 py-6 sm:px-0">
                    <div className="bg-white/90 backdrop-blur-sm rounded-3xl shadow-2xl p-8">
                      <ChatInterface documents={documents} />
                    </div>
                  </div>
                </div>
              </main>
            </div>
          ) : <Navigate to="/login" />} />
          
          {/* Default route */}
          <Route path="/" element={<Navigate to={user ? "/dashboard" : "/login"} />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;