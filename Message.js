function Message({ msg }) {
  return (
    <div className={`message ${msg.sender}`}>
      <div className="bubble">{msg.text}</div>
    </div>
  );
}

export default Message;