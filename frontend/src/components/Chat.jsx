// frontend/src/components/Chat.jsx
import { useState, useEffect, useRef } from "react";
import axios from "axios";

const Chat = () => {
  const [messages, setMessages] = useState([]);
  const [query, setQuery] = useState("");
  const chatRef = useRef(null);

  useEffect(() => {
    chatRef.current?.scrollTo(0, chatRef.current.scrollHeight);
  }, [messages]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    const userMessage = { sender: "user", text: query };
    setMessages((prev) => [...prev, userMessage]);

    try {
      const res = await axios.post("http://localhost:8000/ask", {
        query: query,
      });

      console.log("📦 Backend Response:", res.data); // ← Debug output

      const { intent, result } = res.data;

      const responseMessage = {
        sender: "copilot",
        text: formatResult(intent, result),
      };

      setMessages((prev) => [...prev, responseMessage]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { sender: "copilot", text: "⚠️ Error reaching server." },
      ]);
    }

    setQuery("");
  };

  const formatResult = (intent, result) => {
    if (!result || result.length === 0) return "No data found.";

    switch (intent) {
      case "timetable":
        return result
          .map(
            (item) =>
              `📘 ${item.course} — ${item.start_time} to ${item.end_time} in ${item.room}`
          )
          .join("\n");

      case "faculty":
        return result
          .map(
            (f) => `👩‍🏫 ${f.name} teaches ${f.subject}. Contact: ${f.email}`
          )
          .join("\n");

      case "menu":
        return result
          .map((i) => {
            const item = i.item || "Item";
            const price = i.price ?? "N/A";
            return `🍽️ ${item} - ₹${price}`;
          })
          .join("\n");

      case "events":
        return result
          .map(
            (e) =>
              `📅 ${e.name} on ${e.date} at ${e.location} [${e.category}]`
          )
          .join("\n");

      case "places":
        return result
          .map(
            (p) =>
              `${p.name} (${p.type}) - ${p.description}\n📍 ${p.map_url}`
          )
          .join("\n");

      default:
        return result[0]?.info || "Hmm... I didn’t understand that.";
    }
  };

  return (
    <div
      style={{
        height: "100vh",
        width: "100vw",
        display: "flex",
        flexDirection: "column",
        backgroundColor: "#1e1e1e",
        color: "#fff",
        padding: "1rem",
        boxSizing: "border-box",
      }}
    >
      <h2 style={{ marginBottom: "1rem", fontSize: "2rem" }}>🎓 Campus Copilot</h2>

      <div
        ref={chatRef}
        style={{
          flexGrow: 1,
          overflowY: "auto",
          backgroundColor: "#ffffff",
          color: "#000",
          padding: "1rem",
          borderRadius: "8px",
          marginBottom: "1rem",
          maxHeight: "calc(100vh - 180px)",
        }}
      >
        {messages.map((m, idx) => (
          <div
            key={idx}
            style={{
              marginBottom: "1rem",
              textAlign: m.sender === "user" ? "right" : "left",
            }}
          >
            <strong>{m.sender === "user" ? "You" : "Copilot"}:</strong>
            <p style={{ whiteSpace: "pre-wrap" }}>{m.text}</p>
          </div>
        ))}
      </div>

      <form
        onSubmit={handleSubmit}
        style={{
          display: "flex",
          gap: "0.5rem",
          marginTop: "auto",
        }}
      >
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Ask anything: timetable, food, events..."
          style={{
            flex: 1,
            padding: "0.75rem",
            borderRadius: "6px",
            border: "1px solid #ccc",
            fontSize: "1rem",
          }}
        />
        <button
          type="submit"
          style={{
            padding: "0.75rem 1.25rem",
            borderRadius: "6px",
            backgroundColor: "#22c55e",
            color: "#fff",
            border: "none",
            fontWeight: "bold",
            cursor: "pointer",
          }}
        >
          Ask
        </button>
      </form>
    </div>
  );
};

export default Chat;
