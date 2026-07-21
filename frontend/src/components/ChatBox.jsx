import { useState } from 'react'

export default function ChatBox({ onSend, loading }) {
  const [question, setQuestion] = useState('')
  const submit = (event) => { event.preventDefault(); if (question.trim() && !loading) { onSend(question.trim()); setQuestion('') } }
  return <form className="chatbox" onSubmit={submit}><input value={question} onChange={(e) => setQuestion(e.target.value)} placeholder="Ask about pipeline, delays, billing, or an executive update…" disabled={loading} /><button disabled={loading}>{loading ? 'Thinking…' : 'Send'}</button></form>
}

