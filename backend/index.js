const express = require("express");
const cors = require("cors");
const axios = require("axios");

const app = express();

app.use(cors());
app.use(express.json());

const PORT = 5000;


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
  try {

    const { code, language } = req.body;

    console.log("Received request from frontend");
    console.log("Forwarding request to Flask...");

    const flaskResponse = await axios.post(
      "http://127.0.0.1:8000/review",
      {
        code: code,
        language: language
      },
      // {
      //   timeout: 5000
      // }
    );

    console.log("Response received from Flask");

    res.json(flaskResponse.data);

  } catch (error) {

    console.error("Error connecting to Flask:", error.message);

    res.status(500).json({
      error: "Failed to review code and to connect to AI service"
    });

  }

});


app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});