
import { useState, type FormEvent, type ChangeEvent } from "react";

type Message = {
  role: "user" | "assistant";
  content: string;
};

type UploadResponse = {
  message: string;
  document_id: number;
  filename: string;
  chunks_created: number;
  status: string;
};

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);

  // Document upload states
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);
  const [uploadMessage, setUploadMessage] = useState("");
  const [uploadSuccess, setUploadSuccess] = useState(false);

  function handleFileChange(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0] ?? null;

    setSelectedFile(file);
    setUploadMessage("");
    setUploadSuccess(false);
  }

  async function handleUpload() {
    if (!selectedFile || uploading) return;

    if (!selectedFile.name.toLowerCase().endsWith(".txt")) {
      setUploadMessage("Please select a TXT file.");
      setUploadSuccess(false);
      return;
    }

    if (selectedFile.size > 5 * 1024 * 1024) {
      setUploadMessage("File size must not exceed 5 MB.");
      setUploadSuccess(false);
      return;
    }

    setUploading(true);
    setUploadMessage("");

    try {
      const formData = new FormData();
      formData.append("file", selectedFile);

      const response = await fetch("http://127.0.0.1:8000/api/upload", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        let errorMessage = `Upload failed (HTTP ${response.status}).`;

        try {
          const errorData: { detail?: string } = await response.json();
          if (errorData.detail) {
            errorMessage = errorData.detail;
          }
        } catch {
          // Keep the HTTP error message.
        }

        throw new Error(errorMessage);
      }

      const data: UploadResponse = await response.json();

      setUploadSuccess(true);
      setUploadMessage(
        `Uploaded "${data.filename}" successfully! ${data.chunks_created} chunk(s) added to the knowledge base.`
      );
      setSelectedFile(null);
    } catch (error) {
      console.error("Document upload failed:", error);
      setUploadSuccess(false);
      setUploadMessage(
        error instanceof Error
          ? error.message
          : "Upload failed. Please try again."
      );
    } finally {
      setUploading(false);
    }
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    const text = question.trim();
    if (!text || loading) return;

    setMessages((previous) => [
      ...previous,
      { role: "user", content: text },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question: text }),
      });

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }

      const data: { answer: string } = await response.json();

      setMessages((previous) => [
        ...previous,
        { role: "assistant", content: data.answer },
      ]);
    } catch (error) {
      console.error("Chat request failed:", error);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: "Sorry, I could not generate an answer. Please try again.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-slate-100 p-6">
      <div className="mx-auto flex max-w-3xl flex-col rounded-xl bg-white p-6 shadow-lg">
        <h1 className="text-2xl font-bold text-slate-800">
          Enterprise AI Assistant
        </h1>

        <p className="mt-2 text-sm text-slate-500">
          Upload company documents and ask questions about your knowledge base.
        </p>

        {/* Document upload section */}
        <div className="mt-6 rounded-lg border border-slate-200 bg-slate-50 p-4">
          <h2 className="text-lg font-semibold text-slate-800">
            Upload Document
          </h2>

          <p className="mt-1 text-sm text-slate-500">
            Upload a TXT file to add information to the knowledge base.
            Maximum file size: 5 MB.
          </p>

          <div className="mt-4 flex flex-wrap items-center gap-3">
            <input
              type="file"
              accept=".txt,text/plain"
              onChange={handleFileChange}
              disabled={uploading}
              className="min-w-0 flex-1 text-sm text-slate-700"
            />

            <button
              type="button"
              onClick={handleUpload}
              disabled={!selectedFile || uploading}
              className="rounded-lg bg-green-600 px-5 py-3 font-medium text-white hover:bg-green-700 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {uploading ? "Uploading..." : "Upload Document"}
            </button>
          </div>

          {uploadMessage && (
            <p
              role="status"
              className={`mt-3 rounded-lg p-3 text-sm ${
                uploadSuccess
                  ? "bg-green-100 text-green-800"
                  : "bg-red-100 text-red-800"
              }`}
            >
              {uploadMessage}
            </p>
          )}
        </div>

        {/* Chat section */}
        <h2 className="mt-6 text-lg font-semibold text-slate-800">
          Ask AI Assistant
        </h2>

        <div className="mt-3 flex min-h-[350px] flex-col gap-4 rounded-lg border border-slate-200 p-4">
          {messages.length === 0 && (
            <p className="text-center text-slate-400">
              No messages yet. Ask your first question!
            </p>
          )}

          {messages.map((message, index) => (
            <div
              key={index}
              className={
                message.role === "user"
                  ? "self-end rounded-lg bg-blue-600 p-3 text-white"
                  : "self-start rounded-lg bg-slate-100 p-3 text-slate-800"
              }
            >
              {message.content}
            </div>
          ))}

          {loading && (
            <p className="text-sm text-slate-500">
              AI is thinking...
            </p>
          )}
        </div>

        <form onSubmit={handleSubmit} className="mt-4 flex gap-3">
          <input
            type="text"
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="Ask a question..."
            disabled={loading}
            className="min-w-0 flex-1 rounded-lg border border-slate-300 px-4 py-3 outline-none focus:border-blue-500"
          />

          <button
            type="submit"
            disabled={loading || !question.trim()}
            className="rounded-lg bg-blue-600 px-6 py-3 font-medium text-white disabled:opacity-50"
          >
            {loading ? "Sending..." : "Send"}
          </button>
        </form>
      </div>
    </div>
  );
}

export default App;
