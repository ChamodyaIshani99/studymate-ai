import { useEffect, useState } from "react";

function App() {
  const [status, setStatus] = useState("Checking...");

  useEffect(() => {
    fetch("http://127.0.0.1:8765/api/health")
      .then((response) => response.json())
      .then((data) => setStatus(data.status))
      .catch(() => setStatus("Disconnected"));
  }, []);

  return (
    <div className="min-h-screen bg-slate-950 text-white flex items-center justify-center">
      <div className="text-center p-10 rounded-2xl bg-slate-900 border border-slate-800">

        <h1 className="text-4xl font-bold mb-4">
          StudyMate AI
        </h1>

        <p className="text-slate-400 mb-6">
          Your AI-powered Document Assistant
        </p>

        <div className="bg-slate-800 p-4 rounded-xl">
          Backend Status:
          <span className="ml-2 text-green-400 font-semibold">
            {status}
          </span>
        </div>

      </div>
    </div>
  );
}

export default App;
