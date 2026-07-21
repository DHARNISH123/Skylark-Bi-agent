const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

export async function askQuestion(question) {
  const response = await fetch(`${BASE_URL}/chat`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ question }) })
  const body = await response.json()
  if (!response.ok) throw new Error(body.detail || 'Unable to reach the BI service.')
  return body
}

