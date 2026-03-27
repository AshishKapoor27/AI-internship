import React, { useState } from "react";

function App() {
  const [skills, setSkills] = useState("");
  const [result, setResult] = useState("");

  const getRecommendation = async () => {
    const response = await fetch("http://127.0.0.1:5000/recommend", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ skills: skills }),
    });

    const data = await response.json();
    setResult(data.recommended_role);
  };

  return (
    <div style={{ textAlign: "center", marginTop: "100px" }}>
      <h1>🚀 AI Internship Recommender</h1>

      <input
        type="text"
        placeholder="Enter your skills"
        value={skills}
        onChange={(e) => setSkills(e.target.value)}
        style={{ padding: "10px", width: "300px" }}
      />

      <br /><br />

      <button onClick={getRecommendation}>
        Recommend
      </button>

      <h2>{result}</h2>
    </div>
  );
}

export default App;