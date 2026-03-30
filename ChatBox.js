import { useState } from "react";
import { sendMessage } from "../api";
import Message from "./Message";

function ChatBox() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const handleSend = async () => {
    if (!input.trim()) return;

    const userMsg = { text: input, sender: "user" };
    setMessages((prev) => [...prev, userMsg]);

    setInput("");

    const res = await sendMessage(input);
console.log("API RESPONSE:", res); // 👈 ADD THIS

    const botMsg = { text: res.response, sender: "bot" };
    setMessages((prev) => [...prev, botMsg]);
  };

  return (
    <div className="chat-container">
      <div className="chat-box">
        {messages.map((msg, i) => (
          <Message key={i} msg={msg} />
        ))}
      </div>

      <div className="input-box">
        <input
          type="text"
          className="form-control"
          placeholder="Type message..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
        />
        <button className="btn btn-primary ms-2" onClick={handleSend}>
          Send
        </button>
      </div>
    </div>
  );
}

export default ChatBox;