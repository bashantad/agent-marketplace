import { useState, useEffect } from 'react'
import { Form } from 'react-bootstrap'

export default function SearchBar({ value, onChange, placeholder = 'Search agents...' }) {
  const [input, setInput] = useState(value || '')

  useEffect(() => {
    const timer = setTimeout(() => {
      onChange(input)
    }, 300)
    return () => clearTimeout(timer)
  }, [input])

  return (
    <Form.Control
      type="text"
      placeholder={placeholder}
      value={input}
      onChange={(e) => setInput(e.target.value)}
      size="lg"
    />
  )
}
