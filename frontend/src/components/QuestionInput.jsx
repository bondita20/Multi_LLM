function QuestionInput({
  question,
  setQuestion,
  onAsk,
  onAttachmentClick,
}) {
  return (
    <div className="question-section">
      <div className="chat-input-container">
        <button
          type="button"
          className="attachment-button"
          onClick={onAttachmentClick}
          title="Add files"
        >
          +
        </button>

        <textarea
          className="question-input"
          placeholder="Ask anything..."
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          rows={1}
        />

        <button
          type="button"
          className="ask-button"
          onClick={onAsk}
          disabled={!question.trim()}
          title="Send"
        >
          ➤
        </button>
      </div>
    </div>
  );
}

export default QuestionInput;