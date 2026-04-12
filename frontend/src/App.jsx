import React from 'react'
import { useState } from 'react'
import Editor from "@monaco-editor/react";

function App() {

  const [code, setCode] = useState("");

  return (
    <div>
      <h1>AI Code Reviewer</h1>

      <Editor
        height="400px"
        defaultLanguage="javascript"
        value={code}
        onChange={(value) => setCode(value)}
      />

      <button onClick={() => console.log(code)}>
        Review Code
      </button>

    </div>


  )
}

export default App