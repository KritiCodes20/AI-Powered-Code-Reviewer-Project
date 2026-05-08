// src/components/ReviewCard.jsx

import React from "react";

const ReviewCard = ({ review }) => {

  return (
    <div
      style={{
        backgroundColor: "#1e1e1e",
        color: "white",
        padding: "20px",
        borderRadius: "10px",
        marginBottom: "20px",
        border: "1px solid #333",
        boxShadow: "0 2px 10px rgba(0,0,0,0.3)"
      }}
    >

      <h2
        style={{
          marginBottom: "10px",
          color: "#4CAF50"
        }}
      >
        📄 {review.fileName || "Untitled"}
      </h2>

      <p style={{ marginBottom: "8px" }}>
        💻 <strong>Language:</strong>
        {" "}
        {review.language}
      </p>

      <p style={{ marginBottom: "8px" }}>
        ⭐ <strong>Score:</strong>
        {" "}
        {review.score || "N/A"}/10
      </p>

      <p style={{ marginBottom: "8px" }}>
        📝 <strong>Summary:</strong>
        {" "}
        {review.summary}
      </p>

      <p
        style={{
          color: "#999",
          fontSize: "14px"
        }}
      >
        🕒
        {" "}
        {
          review.createdAt
            ? new Date(
                review.createdAt
              ).toLocaleString()
            : "No Date"
        }
      </p>

    </div>
  );
};

export default ReviewCard;