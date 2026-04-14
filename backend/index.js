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

  const response = {
    summary: "Code looks good overall.",
    issues: [
      {
        line: 1,
        issue: "Example issue",
        severity: "low",
        suggestion: "Fix example"
      }
    ],
    improved_code: code
  };

  res.json(response);
  
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});