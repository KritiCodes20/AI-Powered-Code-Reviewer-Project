const express = require("express");
const cors = require("cors");

const app = express();

app.use(cors());
app.use(express.json());

const PORT = 5000;

app.get("/", (req, res) => {
  res.send("Backend is running ");
});

app.get("/health", (req, res) => {
  res.json({ status: "OK" });
});

app.post("/review", (req, res) => {

  const { code, language } = req.body;

  res.json({
    success: true,
    message: "Dummy review response",
    receivedCode: code,
    language: language
  });
  
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});