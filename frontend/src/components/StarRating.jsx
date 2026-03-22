import { useState } from 'react'

export default function StarRating({ value = 0, onChange, readonly = false, size = '1.2rem' }) {
  const [hover, setHover] = useState(0)

  return (
    <span className="star-rating">
      {[1, 2, 3, 4, 5].map((star) => (
        <span
          key={star}
          className={`star ${star <= (hover || value) ? 'filled' : ''} ${readonly ? 'readonly' : ''}`}
          style={{ fontSize: size }}
          onClick={() => !readonly && onChange && onChange(star)}
          onMouseEnter={() => !readonly && setHover(star)}
          onMouseLeave={() => !readonly && setHover(0)}
        >
          ★
        </span>
      ))}
    </span>
  )
}
