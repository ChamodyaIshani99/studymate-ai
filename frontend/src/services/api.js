
import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8000/api",
  timeout: 120000,
});

// Upload PDF
export const uploadDocument = async (file) => {
  const formData = new FormData();

  formData.append("file", file);

  const response = await API.post(
    "/documents/upload",
    formData
  );

  return response.data;
};

// Ask a question
export const askQuestion = async (question) => {
  const response = await API.post("/chat", {
    question,
  });

  return response.data;
};
