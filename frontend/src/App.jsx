import React, { useState } from "react";
import Editor from "@monaco-editor/react";
import axios from "axios";

function App() {
  const [code, setCode] = useState("");
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);

  const reviewCode = async () => {
    if (!code) {
      alert("Please enter some code first!");
      return;
    }

    try {
      setLoading(true);

      const res = await axios.post(
        "http://localhost:5000/review",
        {
          code: code,
          language: "javascript"
        }
      );

      setResponse(res.data);

    } catch (error) {
      console.error(error);
      alert("Error connecting to backend");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        padding: "40px",
        maxWidth: "900px",
        margin: "auto",
        textAlign: "center"
      }}
    >
      <h1>AI Code Reviewer</h1>

      <Editor
        height="400px"
        defaultLanguage="javascript"
        value={code}
        onChange={(value) => setCode(value || "")}
      />

      <br />

      <button
        onClick={reviewCode}
        style={{
          marginTop: "20px",
          padding: "10px 20px",
          fontSize: "16px"
        }}
      >
        {loading ? "Reviewing..." : "Review Code"}
      </button>

      {response && (
        <div
          style={{
            marginTop: "40px",
            textAlign: "left"
          }}
        >
          <h2>Summary</h2>
          <p>{response.summary}</p>

          <h2>Issues</h2>
          <ul>
            {response.issues.map((issue, index) => (
              <li key={index} style={{ marginBottom: "10px" }}>
                <span
                  style={{
                    color:
                      issue.severity === "high"
                        ? "red"
                        : issue.severity === "medium"
                        ? "orange"
                        : "green"
                  }}
                >
                  {issue.severity.toUpperCase()}
                </span>

                {" — "} {issue.issue}

                <div>
                  <strong>Line:</strong> {issue.line}
                </div>

                <div>
                  <strong>Suggestion:</strong> {issue.suggestion}
                </div>
              </li>
            ))}
          </ul>

          <h2>Improved Code</h2>
          <pre
            style={{
              maxHeight: "250px",
              overflowY: "auto",
              background: "#f5f5f5",
              padding: "10px",
              borderRadius: "5px",
              whiteSpace: "pre-wrap"
            }}
          >
            {response.improved_code}
          </pre>
        </div>
      )}
    </div>
  );
}

export default App;