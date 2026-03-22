import { Carousel } from 'react-bootstrap'

export default function AgentScreenshots({ urls }) {
  if (!urls || urls.length === 0) return null

  return (
    <Carousel className="screenshot-carousel mb-4">
      {urls.map((url, i) => (
        <Carousel.Item key={i}>
          <img
            className="d-block w-100"
            src={url}
            alt={`Screenshot ${i + 1}`}
          />
        </Carousel.Item>
      ))}
    </Carousel>
  )
}
