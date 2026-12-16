# 📚 StudyMate AI – AI-Powered PDF Document Assistant

StudyMate AI is an AI-powered document assistant that allows users to upload PDF documents and ask questions about their content. It uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from uploaded documents and generate context-aware answers using an LLM.

The project combines a React frontend with a Python FastAPI backend, OpenAI embeddings, and ChromaDB vector storage.

## ✨ Features

- **PDF Upload:** Upload PDF documents through a user-friendly interface.
- **Text Extraction:** Extract text content from PDF documents.
- **Text Chunking:** Split extracted text into smaller chunks for efficient retrieval.
- **Embedding Generation:** Convert text chunks into vector embeddings using OpenAI.
- **Vector Storage:** Store embeddings in ChromaDB.
- **Semantic Search:** Retrieve relevant document chunks based on user questions.
- **RAG Pipeline:** Generate answers using retrieved document context.
- **Relevance Filtering:** Apply a distance threshold to filter potentially irrelevant search results.
- **Source References:** Display relevant PDF page numbers and retrieved content.
- **Interactive Chat:** Ask questions and receive AI-generated answers through a React interface.
- **Responsive UI:** Modern dark-themed interface built with React and Tailwind CSS.

## 🛠️ Technologies Used

### Frontend
- React.js
- JavaScript
- Tailwind CSS
- Axios
- Lucide React

### Backend
- Python
- FastAPI
- LangChain
- OpenAI API
- ChromaDB
- PyPDF

### AI / RAG
- Retrieval-Augmented Generation (RAG)
- Text Embeddings
- Semantic Search
- Vector Similarity Search
- Prompt Engineering

### Development Tools
- Visual Studio Code
- Git
- GitHub
- Postman / Swagger UI

## 🏗️ System Architecture

```text
             USER
               |
               v
       React Frontend
               |
               v
         FastAPI Backend
               |
               v
        PDF Processing
               |
               v
        Text Extraction
               |
               v
         Text Chunking
               |
               v
       Embedding Generation
               |
               v
           ChromaDB
        (Vector Storage)
               |
               v
       Semantic Retrieval
               |
               v
       Relevance Filtering
               |
               v
        Retrieved Context
               |
               v
          OpenAI LLM
               |
               v
        Generated Answer
               |
               v
       React Chat Interface
```

## 🔄 How RAG Works in StudyMate AI

The application follows these main steps:

**1. Document Upload**

The user uploads a PDF document through the React frontend.

**2. Text Extraction**

The FastAPI backend extracts text from the uploaded PDF.

**3. Text Chunking**

The extracted text is divided into smaller chunks to improve retrieval efficiency.

**4. Embedding Generation**

OpenAI embedding models convert text chunks into numerical vector representations.

**5. Vector Storage**

The generated embeddings and corresponding document information are stored in ChromaDB.

**6. Semantic Retrieval**

When a user asks a question, the system searches ChromaDB for semantically relevant document chunks.

**7. Relevance Filtering**

Retrieved results are evaluated using distance scores. An experimental threshold is used to filter potentially irrelevant results.

**8. Answer Generation**

Relevant document chunks are passed to the LLM as context to generate an answer.

**9. Source Display**

The frontend displays the generated answer along with relevant source page references.

## 📂 Project Structure

```text
studymate-ai/
│
├── backend/
│   │
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── routes/
│   │   │   ├── documents.py
│   │   │   └── chat.py
│   │   │
│   │   ├── services/
│   │   │   ├── document_loader.py
│   │   │   └── text_splitter.py
│   │   │
│   │   └── rag/
│   │       ├── embeddings.py
│   │       ├── vector_store.py
│   │       └── rag_pipeline.py
│   │
│   ├── data/
│   ├── uploads/
│   ├── chroma_db/
│   ├── .env
│   ├── requirements.txt
│   └── test_rag.py
│
├── frontend/
│   ├── src/
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── index.css
│   │
│   ├── package.json
│   └── index.html
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.10+
- Node.js and npm
- Git
- OpenAI API Key

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/studymate-ai.git

cd studymate-ai
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your actual OpenAI API key.

**Important:** Never commit your `.env` file or expose your API key on GitHub.

### 4. Run the Backend

From the backend directory:

```bash
uvicorn app.main:app --reload
```

Backend API:

```text
http://localhost:8000
```

Swagger API documentation:

```text
http://localhost:8000/docs
```

### 5. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the application:

```text
http://localhost:5173
```

## 🧪 Testing

The application has been manually tested with different questions using a sample PDF document.

| Test Case | Expected Behavior |
|---|---|
| Upload PDF | Document processing succeeds |
| Ask relevant question | Generate an answer using document context |
| Ask unrelated question | Reject irrelevant retrieval results |
| Retrieve source pages | Display relevant page references |
| Filter retrieval results | Accept or reject chunks using distance threshold |

### Example Questions

**Relevant Question:**

```text
What is Machine Learning?
```

Expected: Generate an answer based on the uploaded document.

**Unrelated Question:**

```text
What is the capital of Sri Lanka?
```

Expected: Return a message indicating that relevant information cannot be found in the uploaded document.

## 📖 Key Concepts Learned

Through this project, the following AI and software engineering concepts were explored:

- Understanding Retrieval-Augmented Generation (RAG).
- PDF document processing.
- Text splitting and chunking.
- Vector embeddings.
- Vector databases.
- Semantic similarity search.
- Retrieval relevance filtering.
- Prompt engineering.
- LLM integration.
- REST API development using FastAPI.
- Frontend and backend integration.
- Environment variable management.
- Error handling and debugging.
- Building a full-stack AI application.

## 🚀 Future Improvements

- Support multiple PDF documents.
- Document management and deletion.
- Chat history and conversation management.
- Improved retrieval strategies.
- Better source citations.
- Retrieval evaluation using precision and recall.
- User authentication.
- Deployment to cloud platforms.

## 👩‍💻 Author

**Chamodya**

BSc (Hons) in Information Technology

Interested in Artificial Intelligence, Machine Learning, Generative AI, and Full-Stack Development.


---

⭐ If you find this project interesting, consider giving it a star!

**Built as a hands-on learning project to explore Retrieval-Augmented Generation and AI-powered application development.**
