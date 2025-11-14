# RAG Document Assistant - Frontend Instructions

## Current Status

✅ **Frontend Development Server Running** at http://localhost:5173
✅ **Frontend Build Completed** in `frontend/dist/` directory
✅ **Backend Server Running** at http://127.0.0.1:8000

## How to Access the Application

### Method 1: Development Server (Recommended for Testing)
1. Open your browser and go to: http://localhost:5173
2. You'll see the login page of the RAG Document Assistant
3. You can sign up for a new account or log in with existing credentials

### Method 2: Production Build
The frontend has been built and is available in the `frontend/dist/` directory.
This can be served by the Django backend or any web server.

## Frontend Features

### Authentication
- **Login/Signup**: Secure user authentication
- **Session Management**: Persistent login sessions

### Document Management
- **File Upload**: Drag and drop interface for PDF files
- **Upload Progress**: Real-time progress indicators
- **Document List**: View uploaded documents

### Chat Interface
- **Natural Language Queries**: Ask questions about your documents
- **Source Attribution**: See which documents contain the information
- **Favorite Queries**: Save important questions for quick access
- **Responsive Design**: Works on desktop and mobile devices

### UI Components
- **Modern Design**: Clean, professional interface using Tailwind CSS
- **Real-time Feedback**: Loading indicators and status messages
- **Error Handling**: Clear error messages and recovery options

## How to Use the Application

### 1. Authentication
- Navigate to http://localhost:5173
- Click "Sign Up" to create a new account or "Login" if you already have one
- Enter your credentials and submit

### 2. Upload Documents
- After logging in, you'll be redirected to the dashboard
- Click on "Upload Documents" in the navigation
- Drag and drop PDF files or click to select files
- Click "Upload Documents" to process your files
- Wait for the upload and processing to complete (happens in the background)

### 3. Chat with Your Documents
- Click on "Chat" in the navigation
- Type your question in the input field at the bottom
- Press Enter or click the arrow button to submit
- View the AI-generated answer with source attribution

### 4. Example Questions
Try these example questions after uploading documents:
- "What is this document about?"
- "Summarize the key points"
- "Explain the main concepts"
- "Find specific information about [topic]"

## Technical Details

### Frontend Stack
- **React**: JavaScript library for building user interfaces
- **React Router**: Client-side routing
- **Axios**: HTTP client for API requests
- **Tailwind CSS**: Utility-first CSS framework
- **Vite**: Fast build tool and development server

### API Integration
The frontend communicates with the backend through these endpoints:
- `/api/auth/login` - User authentication
- `/api/auth/signup` - User registration
- `/api/documents/upload` - Document upload
- `/api/query` - Document querying
- `/api/favorites` - Favorite queries management

### Build Process
- **Development**: `npm run dev` - Starts development server with hot reloading
- **Production**: `npm run build` - Creates optimized build in `dist/` directory
- **Preview**: `npm run preview` - Serves production build locally

## Troubleshooting

### Common Issues
1. **CORS Errors**: Make sure the backend server is running
2. **Network Errors**: Check that both frontend (port 5173) and backend (port 8000) are running
3. **Authentication Issues**: Clear browser cache and cookies if login problems persist

### Ports
- **Frontend Dev Server**: http://localhost:5173
- **Backend Server**: http://127.0.0.1:8000

## Next Steps

1. Try uploading your own PDF documents
2. Experiment with different types of questions
3. Explore the code in the `frontend/src/` directory
4. Customize the UI/UX as needed
5. Deploy the application to a production environment

## Files Created/Modified

1. `frontend/dist/` - Production build of the frontend
2. `FRONTEND_INSTRUCTIONS.md` - This file with instructions