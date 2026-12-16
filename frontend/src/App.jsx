
import { useState, useRef } from "react";

import {
  FileText,
  Upload,
  Send,
  Bot,
  User,
  Loader2,
  BookOpen,
  Sparkles,
  CheckCircle,
  AlertCircle,
  Plus,
  MessageSquare,
  X,
} from "lucide-react";

import {
  uploadDocument,
  askQuestion,
} from "./services/api";


function App() {

  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [documentReady, setDocumentReady] = useState(false);
  const [documentInfo, setDocumentInfo] = useState(null);

  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [chatLoading, setChatLoading] = useState(false);

  const [error, setError] = useState("");

  const fileInputRef = useRef(null);


  // Handle PDF selection
  const handleFileChange = (event) => {

    const selectedFile = event.target.files?.[0];

    if (!selectedFile) return;

    setError("");

    if (selectedFile.type !== "application/pdf") {
      setError("Please select a PDF file.");
      return;
    }

    if (selectedFile.size > 10 * 1024 * 1024) {
      setError("PDF must be smaller than 10 MB.");
      return;
    }

    setFile(selectedFile);
  };


  // Upload PDF
  const handleUpload = async () => {

    if (!file) return;

    try {

      setUploading(true);
      setError("");

      const result = await uploadDocument(file);

      setDocumentReady(true);
      setDocumentInfo(result);

      setMessages([]);

    } catch (err) {

      setError(
        err.response?.data?.detail ||
        "Document upload failed. Please try again."
      );

    } finally {

      setUploading(false);

    }
  };


  // Send question
  const handleSendMessage = async () => {

    if (!question.trim() || !documentReady || chatLoading) {
      return;
    }

    const userQuestion = question.trim();

    setMessages((previous) => [
      ...previous,
      {
        role: "user",
        content: userQuestion,
      },
    ]);

    setQuestion("");
    setChatLoading(true);
    setError("");

    try {

      const result = await askQuestion(userQuestion);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: result.answer,
          sources: result.sources || [],
        },
      ]);

    } catch (err) {

      setError(
        err.response?.data?.detail ||
        "Unable to generate an answer."
      );

    } finally {

      setChatLoading(false);

    }
  };


  // Enter key support
  const handleKeyDown = (event) => {

    if (event.key === "Enter" && !event.shiftKey) {

      event.preventDefault();

      handleSendMessage();

    }
  };


  // Reset chat and upload another PDF
  const handleNewDocument = () => {

    setFile(null);
    setDocumentReady(false);
    setDocumentInfo(null);
    setMessages([]);
    setQuestion("");
    setError("");

    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  };


  return (

    <div className="min-h-screen bg-[#0b1020] text-white flex">

      {/* SIDEBAR */}

      <aside className="w-72 bg-[#11182a] border-r border-slate-800 p-5 hidden md:flex flex-col">

        <div className="flex items-center gap-3 mb-10">

          <div className="bg-indigo-600 p-2.5 rounded-xl">
            <BookOpen size={23} />
          </div>

          <div>
            <h1 className="font-bold text-xl">
              StudyMate AI
            </h1>

            <p className="text-xs text-slate-400">
              Document Assistant
            </p>
          </div>

        </div>


        <button
          onClick={handleNewDocument}
          className="w-full flex items-center justify-center gap-2 bg-indigo-600 hover:bg-indigo-500 p-3 rounded-xl font-medium transition"
        >
          <Plus size={18} />
          New Document
        </button>


        <div className="mt-9">

          <p className="text-xs text-slate-500 uppercase tracking-wider mb-4">
            Workspace
          </p>

          <div className="flex items-center gap-3 text-slate-300 p-3 bg-slate-800/60 rounded-xl">

            <MessageSquare size={18} />

            <span className="text-sm">
              Document Chat
            </span>

          </div>

        </div>


        <div className="mt-9">

          <p className="text-xs text-slate-500 uppercase tracking-wider mb-4">
            Uploaded Document
          </p>

          {documentReady ? (

            <div className="bg-slate-800/60 p-3 rounded-xl">

              <div className="flex items-center gap-2">

                <FileText className="text-indigo-400" size={20} />

                <span className="text-sm truncate">
                  {documentInfo?.filename}
                </span>

              </div>

              <div className="mt-3 text-xs text-slate-400">

                {documentInfo?.total_pages} pages

                <span className="mx-2">•</span>

                {documentInfo?.total_chunks} chunks

              </div>

              <div className="flex items-center gap-2 text-green-400 text-xs mt-3">

                <CheckCircle size={14} />

                Ready to chat

              </div>

            </div>

          ) : (

            <p className="text-sm text-slate-500">
              No document uploaded yet.
            </p>

          )}

        </div>


        <div className="mt-auto text-xs text-slate-500">
          StudyMate AI v1.0
        </div>

      </aside>


      {/* MAIN CONTENT */}

      <main className="flex-1 flex flex-col min-w-0">


        {/* HEADER */}

        <header className="h-16 border-b border-slate-800 flex items-center justify-between px-5 md:px-8">

          <div className="flex items-center gap-2">

            <Sparkles className="text-indigo-400" size={19} />

            <span className="font-semibold">
              AI Document Chat
            </span>

          </div>

          <div className="flex items-center gap-2 text-xs text-green-400">

            <span className="w-2 h-2 rounded-full bg-green-400"></span>

            AI Assistant

          </div>

        </header>


        {/* CHAT AREA */}

        <section className="flex-1 overflow-y-auto p-5 md:p-10">

          {!documentReady && (

            <div className="max-w-2xl mx-auto mt-10 md:mt-20">

              <div className="text-center mb-10">

                <div className="inline-flex bg-indigo-500/10 p-5 rounded-2xl mb-5">

                  <Bot size={42} className="text-indigo-400" />

                </div>

                <h2 className="text-3xl font-bold mb-3">
                  Chat with your documents
                </h2>

                <p className="text-slate-400">
                  Upload a PDF and let AI help you understand its content.
                </p>

              </div>


              {/* UPLOAD CARD */}

              <div className="bg-[#151e32] border border-slate-700 rounded-2xl p-7">

                <div
                  onClick={() => fileInputRef.current?.click()}
                  className="border-2 border-dashed border-slate-600 hover:border-indigo-500 rounded-xl p-10 text-center cursor-pointer transition"
                >

                  <Upload
                    size={35}
                    className="mx-auto text-indigo-400 mb-4"
                  />

                  <h3 className="font-semibold mb-2">
                    Upload your PDF
                  </h3>

                  <p className="text-sm text-slate-400">
                    Click to browse your files
                  </p>

                  <p className="text-xs text-slate-500 mt-3">
                    PDF files only • Maximum 10 MB
                  </p>

                </div>


                <input
                  ref={fileInputRef}
                  type="file"
                  accept=".pdf,application/pdf"
                  onChange={handleFileChange}
                  className="hidden"
                />


                {file && (

                  <div className="mt-5 bg-slate-800 p-3 rounded-xl flex items-center justify-between">

                    <div className="flex items-center gap-3 min-w-0">

                      <FileText className="text-indigo-400 shrink-0" />

                      <span className="text-sm truncate">
                        {file.name}
                      </span>

                    </div>

                    <button
                      onClick={() => setFile(null)}
                      className="text-slate-400 hover:text-white ml-2"
                    >
                      <X size={18} />
                    </button>

                  </div>

                )}


                <button
                  onClick={handleUpload}
                  disabled={!file || uploading}
                  className="w-full mt-5 bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 disabled:cursor-not-allowed p-3 rounded-xl font-semibold flex items-center justify-center gap-2 transition"
                >

                  {uploading ? (

                    <>
                      <Loader2 size={19} className="animate-spin" />
                      Processing Document...
                    </>

                  ) : (

                    <>
                      <Upload size={18} />
                      Upload & Process PDF
                    </>

                  )}

                </button>

              </div>


              <div className="text-center text-xs text-slate-500 mt-5">
                Your document is processed using Retrieval Augmented Generation (RAG).
              </div>

            </div>

          )}


          {/* MESSAGES */}

          {documentReady && (

            <div className="max-w-3xl mx-auto space-y-8">

              {messages.length === 0 && (

                <div className="text-center mt-16 mb-10">

                  <div className="inline-flex bg-indigo-500/10 p-4 rounded-2xl mb-4">

                    <Sparkles size={32} className="text-indigo-400" />

                  </div>

                  <h2 className="text-2xl font-bold mb-2">
                    Your document is ready!
                  </h2>

                  <p className="text-slate-400 text-sm">
                    Ask any question about your uploaded PDF.
                  </p>

                </div>

              )}


              {messages.map((message, index) => (

                <div
                  key={index}
                  className="flex gap-4"
                >

                  <div className={`w-9 h-9 rounded-xl flex items-center justify-center shrink-0 ${
                    message.role === "user"
                    ? "bg-slate-700"
                    : "bg-indigo-600"
                  }`}>

                    {message.role === "user" ? (
                      <User size={19} />
                    ) : (
                      <Bot size={19} />
                    )}

                  </div>


                  <div className="flex-1 min-w-0">

                    <p className="font-semibold text-sm mb-2">

                      {message.role === "user"
                        ? "You"
                        : "StudyMate AI"}

                    </p>


                    <div className="text-slate-300 text-sm leading-7 whitespace-pre-wrap break-words">

                      {message.content}

                    </div>


                    {message.sources?.length > 0 && (

                      <div className="mt-5 bg-[#151e32] border border-slate-700 rounded-xl p-4">

                        <div className="flex items-center gap-2 mb-3">

                          <BookOpen
                            size={17}
                            className="text-indigo-400"
                          />

                          <span className="text-sm font-semibold">
                            Sources
                          </span>

                        </div>


                        <div className="space-y-3">

                          {message.sources.map((source, sourceIndex) => (

                            <div
                              key={sourceIndex}
                              className="bg-slate-800/70 p-3 rounded-lg"
                            >

                              <div className="flex items-center justify-between mb-2">

                                <span className="text-xs text-indigo-300">
                                  Page {source.page}
                                </span>

                                <span className="text-xs text-slate-500">
                                  Source {sourceIndex + 1}
                                </span>

                              </div>

                              <p className="text-xs text-slate-400 leading-5">
                                {source.content}
                              </p>

                            </div>

                          ))}

                        </div>

                      </div>

                    )}

                  </div>

                </div>

              ))}


              {chatLoading && (

                <div className="flex items-center gap-4">

                  <div className="w-9 h-9 rounded-xl bg-indigo-600 flex items-center justify-center">

                    <Bot size={19} />

                  </div>

                  <div className="flex items-center gap-2 text-slate-400 text-sm">

                    <Loader2 size={17} className="animate-spin" />

                    StudyMate AI is thinking...

                  </div>

                </div>

              )}

            </div>

          )}


          {/* ERROR MESSAGE */}

          {error && (

            <div className="max-w-3xl mx-auto mt-5 flex items-start gap-2 bg-red-500/10 border border-red-500/30 text-red-300 p-4 rounded-xl text-sm">

              <AlertCircle size={18} className="shrink-0" />

              {error}

            </div>

          )}

        </section>


        {/* MESSAGE INPUT */}

        {documentReady && (

          <div className="border-t border-slate-800 p-5 md:p-7">

            <div className="max-w-3xl mx-auto">

              <div className="flex items-end gap-3 bg-[#151e32] border border-slate-700 rounded-2xl p-3 focus-within:border-indigo-500 transition">

                <textarea
                  value={question}
                  onChange={(event) => setQuestion(event.target.value)}
                  onKeyDown={handleKeyDown}
                  placeholder="Ask something about your PDF..."
                  rows={1}
                  disabled={chatLoading}
                  className="flex-1 bg-transparent outline-none resize-none text-sm text-white placeholder:text-slate-500 p-2 max-h-32"
                />


                <button
                  onClick={handleSendMessage}
                  disabled={!question.trim() || chatLoading}
                  className="bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 p-3 rounded-xl transition"
                >

                  <Send size={19} />

                </button>

              </div>

              <p className="text-center text-xs text-slate-500 mt-3">
                AI responses are generated using your uploaded document.
              </p>

            </div>

          </div>

        )}

      </main>

    </div>

  );

}

export default App;
