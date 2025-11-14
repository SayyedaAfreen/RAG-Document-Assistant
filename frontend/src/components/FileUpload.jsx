import React, { useState } from 'react';
import axios from 'axios';

const FileUpload = ({ onDocumentsUploaded }) => {
  const [files, setFiles] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [message, setMessage] = useState('');
  const [uploadProgress, setUploadProgress] = useState(0);
  const [processingInfo, setProcessingInfo] = useState('');

  const handleFileChange = (e) => {
    const selectedFiles = Array.from(e.target.files);
    setFiles(selectedFiles);
    setMessage('');
    setProcessingInfo('');
  };

  const handleUpload = async () => {
    if (files.length === 0) {
      setMessage('Please select at least one file');
      return;
    }

    setUploading(true);
    setMessage('');
    setUploadProgress(0);
    setProcessingInfo('Uploading files...');

    const formData = new FormData();
    files.forEach((file) => {
      formData.append('files', file);
    });

    try {
      // Create an AbortController for timeout
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 120000); // 2 minute timeout
      const response = await axios.post('/api/documents/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
        onUploadProgress: (progressEvent) => {
          if (progressEvent.total) {
            const progress = Math.round((progressEvent.loaded * 100) / progressEvent.total);
            setUploadProgress(progress);
            setProcessingInfo(`Uploading: ${progress}%`);
          }
        },
        signal: controller.signal
      });
      clearTimeout(timeoutId);

      // Safely extract response data with default values
      const responseData = response.data || {};
      const processed_documents = responseData.processed_documents || responseData.processedDocuments || 0;
      const total_chunks = responseData.total_chunks || responseData.totalChunks || 0;
      const processing_time = responseData.processing_time || responseData.processingTime || responseData.response_time || responseData.responseTime || 0;
      const responseMessage = responseData.message || 'Upload completed successfully';

      // Format the message with safe number handling
      const processedCount = processed_documents || 0;
      const totalChunks = total_chunks || 0;
      const processingTime = processing_time || 0;

      setMessage(`${responseMessage} Successfully uploaded ${processedCount} documents with ${totalChunks} chunks in ${processingTime.toFixed(2)} seconds! Documents are now ready for querying.`);
      setProcessingInfo(`Processing completed in ${processingTime.toFixed(2)} seconds`);
      onDocumentsUploaded(files);
      setFiles([]);
    } catch (error) {
      console.error('Upload error:', error);
      console.error('Error response:', error.response);
      
      // Provide more detailed error information
      let errorMessage = 'Error uploading files. Please try again.';
      
      if (error.response) {
        // Server responded with error status
        if (error.response.data && error.response.data.error) {
          errorMessage = `Server Error: ${error.response.data.error}`;
        } else if (error.response.status === 500) {
          errorMessage = 'Server error (500). Please check server logs.';
        } else if (error.response.status === 400) {
          errorMessage = 'Bad request (400). Please check file format and size.';
        } else if (error.response.status === 404) {
          errorMessage = 'Upload endpoint not found (404). Please check server configuration.';
        }
      } else if (error.request) {
        // Request was made but no response received
        errorMessage = 'Network error. Please ensure the server is running and accessible.';
      } else {
        // Something else happened
        errorMessage = `Upload error: ${error.message}`;
      }
      
      setMessage(errorMessage);
      setProcessingInfo('Upload failed');
    } finally {
      setUploading(false);
      // Don't reset progress here so user can see final state
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-center w-full">
        <label className="flex flex-col items-center justify-center w-full h-48 border-2 border-dashed rounded-lg cursor-pointer border-gray-300 hover:border-gray-400 bg-gray-50 hover:bg-gray-100">
          <div className="flex flex-col items-center justify-center pt-5 pb-6">
            <div className="w-10 h-10 mb-4 text-gray-500">
              <svg className="w-full h-full" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.5" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"></path>
              </svg>
            </div>
            <p className="mb-2 text-sm font-medium text-gray-700">
              <span className="text-blue-600">Click to upload</span> or drag and drop
            </p>
            <p className="text-xs text-gray-500">
              PDF files only (MAX. 10MB)
            </p>
          </div>
          <input 
            type="file" 
            className="hidden" 
            multiple 
            accept=".pdf" 
            onChange={handleFileChange}
            disabled={uploading}
          />
        </label>
      </div>
      
      {uploading && (
        <div className="bg-gray-50 rounded-lg p-4 border border-gray-200">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm font-medium text-gray-700">Processing...</span>
            <span className="text-sm font-medium text-blue-600">{uploadProgress}%</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div 
              className="bg-blue-600 h-2 rounded-full transition-all duration-300 ease-out" 
              style={{ width: `${uploadProgress}%` }}
            ></div>
          </div>
          {processingInfo && (
            <div className="mt-2 text-xs text-blue-700">
              {processingInfo}
            </div>
          )}
          <div className="mt-1 text-xs text-gray-500">
            Using Gemini AI for faster processing
          </div>
        </div>
      )}
      
      {files.length > 0 && !uploading && (
        <div className="bg-gray-50 rounded-lg p-4 border border-gray-200">
          <div className="flex items-center mb-3">
            <svg className="w-5 h-5 text-blue-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
            </svg>
            <h3 className="text-sm font-semibold text-gray-900">Selected Files</h3>
          </div>
          <ul className="space-y-2">
            {files.map((file, index) => (
              <li key={index} className="flex items-center justify-between p-2 bg-white rounded border border-gray-200">
                <div className="flex items-center">
                  <svg className="w-4 h-4 text-gray-500 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
                  </svg>
                  <span className="font-medium text-gray-700 truncate max-w-xs text-sm">{file.name}</span>
                </div>
                <span className="text-xs font-medium text-gray-500">
                  {(file.size / 1024 / 1024).toFixed(2)} MB
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}
      
      <button
        onClick={handleUpload}
        disabled={uploading || files.length === 0}
        className={`w-full py-2 px-4 rounded-lg font-medium flex items-center justify-center text-sm ${
          uploading || files.length === 0
            ? 'bg-gray-200 text-gray-400 cursor-not-allowed'
            : 'bg-blue-600 text-white hover:bg-blue-700'
        }`}
      >
        {uploading ? (
          <>
            <svg className="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            Processing...
          </>
        ) : (
          <>
            <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"></path>
            </svg>
            Upload Documents
          </>
        )}
      </button>
      
      {message && (
        <div className={`p-4 rounded-lg text-sm flex items-start ${
          message.includes('Error') 
            ? 'bg-red-50 text-red-700 border border-red-200' 
            : 'bg-green-50 text-green-700 border border-green-200'
        }`}>
          {message.includes('Error') ? (
            <svg className="w-5 h-5 mr-2 mt-0.5 flex-shrink-0 text-red-500" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
          ) : (
            <svg className="w-5 h-5 mr-2 mt-0.5 flex-shrink-0 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
          )}
          <span className="font-medium">{message}</span>
        </div>
      )}
    </div>
  );
};

export default FileUpload;