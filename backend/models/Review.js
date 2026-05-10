const mongoose = require("mongoose");

const reviewSchema = new mongoose.Schema({
  code: {
    type: String,
    required: true
  },
  language: {
    type: String,
    default: "javascript"
  },
  issues: {
    type: Array,
    default: []
  },
  summary: {
    type: String,
    default: ""
  },
  improved_code: {
    type: String,
    default: ""
  },
  createdAt: {
    type: Date,
    default: Date.now
  }
});

module.exports = mongoose.model("Review", reviewSchema);