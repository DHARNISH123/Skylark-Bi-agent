export default function Message({ role, text }) {
  return <article className={`message ${role}`}><span>{role === 'user' ? 'You' : 'Skylark BI'}</span><div>{text}</div></article>
}

