import React, { useState } from "react";
import Editor from "@monaco-editor/react";
import { reviewCode } from "./services/api";

function App() {
  const [code, setCode] = useState("");
  const [language, setLanguage] = useState("javascript");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleReview = async () => {
    if (!code.trim()) {
      alert("Please enter code first!");
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const data = await reviewCode(code, language);
      setResult(data);
    } catch (error) {
      console.error(error);
      setError("Error reviewing code ❌. Make sure backend is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        padding: "20px",
        maxWidth: "1100px",
        margin: "auto",
        backgroundColor: "#121212",
        color: "white",
        minHeight: "100vh",
      }}
    >
      <h1 style={{ textAlign: "center" }}>🚀 AI Code Reviewer</h1>

      {/* Language Selector */}
      <div style={{ textAlign: "center", marginBottom: "15px" }}>
        <select
          value={language}
          onChange={(e) => setLanguage(e.target.value)}
          style={{ padding: "6px", borderRadius: "5px" }}
        >
          <option value="javascript">JavaScript</option>
          <option value="python">Python</option>
          <option value="java">Java</option>
        </select>
      </div>

      {/* Code Editor */}
      <Editor
        height="400px"
        language={language}
        theme="vs-dark"
        value={code}
        options={{
          fontSize: 15,
          minimap: { enabled: false },
          padding: { top: 10 },
        }}
        onChange={(value) => setCode(value || "")}
      />

      {/* Button */}
      <div style={{ textAlign: "center" }}>
        <button
          onClick={handleReview}
          disabled={loading}
          style={{
            marginTop: "20px",
            padding: "10px 20px",
            backgroundColor: loading ? "#555" : "#4CAF50",
            color: "white",
            border: "none",
            borderRadius: "6px",
            cursor: loading ? "not-allowed" : "pointer",
            fontSize: "16px",
          }}
        >
          {loading ? "Reviewing..." : "Review Code"}
        </button>
      </div>

      {/* Error */}
      {error && (
        <p style={{ color: "#ff4d4d", textAlign: "center", marginTop: "10px" }}>
          {error}
        </p>
      )}

      {/* RESULT */}
      {result && typeof result === "object" && (
        <div style={{ marginTop: "30px" }}>
          
          {/* Summary Card */}
          <div
            style={{
              background: "#1e1e1e",
              padding: "15px",
              borderRadius: "10px",
              marginBottom: "20px",
            }}
          >
            <h3>📊 Summary</h3>
            <p>{result.summary || "No summary available"}</p>
          </div>

          {/* Issues */}
          <h3>
            ⚠️ Issues{" "}
            <span
              style={{
                background: "#ff4d4d",
                padding: "4px 8px",
                borderRadius: "5px",
              }}
            >
              {(result.issues || []).length}
            </span>
          </h3>

          {(result.issues || []).length === 0 ? (
            <p style={{ color: "#52c41a" }}>✅ No issues found</p>
          ) : (
            (result.issues || []).map((issue, index) => {
              const color =
                issue.severity === "high"
                  ? "#ff4d4d"
                  : issue.severity === "medium"
                  ? "#ffa500"
                  : "#52c41a";

              return (
                <div
                  key={index}
                  style={{
                    background: "#1e1e1e",
                    padding: "12px",
                    marginBottom: "10px",
                    borderRadius: "8px",
                    borderLeft: `6px solid ${color}`,
                  }}
                >
                  <p><strong>📍 Line:</strong> {issue.line}</p>
                  <p><strong>🚨 Issue:</strong> {issue.issue}</p>
                  <p><strong>💡 Suggestion:</strong> {issue.suggestion}</p>
                  <p style={{ color, fontWeight: "bold" }}>
                    ⚡ Severity: {issue.severity?.toUpperCase()}
                  </p>
                </div>
              );
            })
          )}

          {/* Improved Code */}
          {result.improved_code && (
            <div style={{ marginTop: "25px" }}>
              <h3>✅ Improved Code</h3>

              <Editor
                height="300px"
                language={language}
                theme="vs-dark"
                value={result.improved_code}
                options={{
                  readOnly: true,
                  minimap: { enabled: false },
                  fontSize: 14,
                }}
              />
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default App;