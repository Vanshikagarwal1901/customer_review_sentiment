import { useState } from "react";
import axios from "axios";

function App() {
  const [text, setText] = useState("");
  const [result, setResult] = useState(null);

  const analyzeSentiment = async () => {
    try {
      const response = await axios.post("http://127.0.0.1:8000/analyze", { text });
      setResult(response.data);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h1>Customer Sentiment Alert 🚀</h1>
      <textarea
        rows="4"
        cols="50"
        placeholder="Type customer feedback..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <br />
      <button onClick={analyzeSentiment}>Analyze</button>

      {result && (
        <div style={{ marginTop: "20px" }}>
          <h3>Result:</h3>
          <p><b>Sentiment:</b> {result.sentiment}</p>
          <p><b>Confidence:</b> {result.confidence.toFixed(2)}</p>
          {result.alert_triggered && <p style={{color:"red"}}>🚨 Alert Sent!</p>}
        </div>
      )}
    </div>
  );
}

export default App;
