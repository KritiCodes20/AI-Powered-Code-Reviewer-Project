const express = require("express");
const cors = require("cors");
const axios = require("axios");

const app = express();

app.use(cors());
app.use(express.json());

const PORT = 5000;

// Logging Middleware (From your Stashed changes)
// This helps you see requests in the terminal as they happen
app.use((req, res, next) => {
  console.log(`${new Date().toISOString()} - ${req.method} ${req.url}`);
  next();
});

// Root route
app.get("/", (req, res) => {
  res.send("Backend is running");
});

// Health route
app.get("/health", (req, res) => {
  res.json({ status: "OK" });
});

// Review route (Node → Flask connection)
app.post("/review", async (req, res) => {
  const { code, language } = req.body;

  if (!code || code.trim() === "") {
    return res.status(400).json({
      summary: "No code provided",
      issues: [],
      improved_code: ""
    });
  }

  console.log(`Reviewing ${language} code...`);
  console.log("Forwarding request to Flask AI Service...");

  try {
    // IMPORTANT: Check your Flask port. 
    // Use "http://127.0.0.1:8000/review" OR "http://127.0.0.1:5001/analyze" 
    // depending on your Python code. I'll use 8000/review based on your Upstream.
    const aiServiceResponse = await axios.post("http://127.0.0.1:8000/review",
      {code, language},
      { timeout: 10000 } // ⏱ timeout protection - so that user will not have to wit for too long
    );

    console.log("Response received from Flask ✅");
    
    // Send the AI's actual results back to the frontend
    const data = aiServiceResponse.data;
    console.log("AI response:", data);

    res.json(data);


    // ❌ AI returned error
    if (!data || data.error) {
      return res.status(500).json({
        success: false,
        summary: "AI could not process the code",
        issues: [],
        improved_code: "",
        error: data?.error || "Unknown AI error"
      });
    }

    // ✅ Normalize response
    return res.json({
      success: true,
      summary: data.summary || "No summary available",
      issues: data.issues || [],
      improved_code: data.improved_code || ""
    });


  } catch (error) {
    console.error("Error connecting to AI Service ❌:", error.message);
    
    return res.status(500).json({
      success: false,
      summary: "AI service not responding",
      issues: [],
      improved_code: "",
      error: error.message
    });

  }
});


app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});