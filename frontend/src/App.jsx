import { useState } from 'react'
import ChatBox from './components/ChatBox.jsx'
import Message from './components/Message.jsx'
import { askQuestion } from './services/api.js'

export default function App() {
  const [messages, setMessages] = useState([{ role: 'assistant', text: 'Ask me about your Monday.com pipeline, operations, billing, or request a leadership update.' }])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  async function send(question) {
    setError(''); setMessages((items) => [...items, { role: 'user', text: question }]); setLoading(true)
    try { const data = await askQuestion(question); setMessages((items) => [...items, { role: 'assistant', text: data.answer }]) }
    catch (err) { setError(err.message) }
    finally { setLoading(false) }
  }
  return <main><header><p className="eyebrow">SKYLARK</p><h1>Business Intelligence Agent</h1><p>Live, grounded answers from your Monday.com boards.</p></header><section className="chat" aria-live="polite">{messages.map((message, i) => <Message key={i} {...message} />)}{loading && <p className="loading">Reading board data and preparing your answer…</p>}</section>{error && <p className="error">{error}</p>}<ChatBox onSend={send} loading={loading} /></main>
}

