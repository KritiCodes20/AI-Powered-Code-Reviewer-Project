const express = require("express");
const cors = require("cors");
const axios = require("axios");
const mongoose = require("mongoose");
require("dotenv").config();

const Review = require("./models/Review"); // ✅ import model

const app = express();

app.use(cors());
app.use(express.json());

const PORT = 5000;

function validateAIResponse(data) {

  return (
    data &&
    typeof data.summary === "string" &&
    Array.isArray(data.issues) &&
    typeof data.improved_code === "string"
  );

}

/* =========================
   ✅ MongoDB Connection
========================= */
// mongoose.connect(process.env.MONGO_URI, {
//   useNewUrlParser: true,
//   useUnifiedTopology: true
// })
// .then(() => console.log("MongoDB Connected ✅"))
// .catch((err) => {
//   console.error("MongoDB Error ❌", err);
//   process.exit(1);
// });
mongoose.connect(process.env.MONGO_URI)
  .then(() => console.log("MongoDB Connected ✅"))
  .catch((err) => console.log("MongoDB Error ❌", err));

/* =========================
   ✅ Logging Middleware
========================= */
app.use((req, res, next) => {
  console.log(`${new Date().toISOString()} - ${req.method} ${req.url}`);
  next();
});

/* =========================
   ✅ Routes
========================= */

// Root
app.get("/", (req, res) => {
  res.send("Backend is running");
});

// Health
app.get("/health", (req, res) => {
  res.json({ status: "OK" });
});

// 🔥 Review Route
app.post("/review", async (req, res) => {
  const { code, language } = req.body;

  if (!code || code.trim() === "") {
    return res.status(400).json({
      success: false,
      summary: "No code provided",
      issues: [],
      improved_code: ""
    });
  }

  try {
    const aiResponse = await axios.post(
      "http://127.0.0.1:8000/review",
      { code, language },
      { timeout: 20000 }
    );

    const data = aiResponse.data;

    if (!validateAIResponse(data)) {

      return res.status(500).json({
        success: false,
        summary: "Invalid AI response structure",
        issues: [],
        improved_code: ""
      });

    }

    if (!data || data.error) {
      return res.status(500).json({
        success: false,
        summary: "AI failed",
        issues: [],
        improved_code: "",
        error: data?.error || "Unknown error"
      });
    }

    return res.json({
      success: true,
      summary: data.summary,
      issues: data.issues,
      improved_code: data.improved_code
    });

  } catch (error) {
    console.error("Error ❌:", error.message);

    return res.status(500).json({
      success: false,
      summary: "AI service error",
      issues: [],
      improved_code: "",
      error: error.message
    });
  }
});

app.post("/reviews", async (req, res) => {

  try {

    const review = await Review.create(req.body);

    res.status(201).json({
      success: true,
      message: "Review saved successfully"
    });

  } catch (error) {

    console.error("Save Error ❌:", error.message);

    res.status(500).json({
      success: false,
      error: error.message
    });

  }

});

/* =========================
   ✅ Fetch Saved Reviews (BONUS)
========================= */
app.get("/reviews", async (req, res) => {
  const reviews = await Review.find().sort({ createdAt: -1 });
  res.json(reviews);
});

/* =========================
   ✅ Start Server
========================= */
app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});