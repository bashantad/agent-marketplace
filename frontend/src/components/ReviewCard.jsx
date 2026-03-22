import { Card, Button } from 'react-bootstrap'
import StarRating from './StarRating'

export default function ReviewCard({ review, currentUserId, onDelete }) {
  return (
    <Card className="mb-3">
      <Card.Body>
        <div className="d-flex justify-content-between align-items-start">
          <div>
            <StarRating value={review.rating} readonly size="1rem" />
            <strong className="ms-2">{review.title || 'Review'}</strong>
          </div>
          {currentUserId === review.user?.id && onDelete && (
            <Button variant="outline-danger" size="sm" onClick={() => onDelete(review.id)}>
              Delete
            </Button>
          )}
        </div>
        <p className="mt-2 mb-1">{review.body}</p>
        <small className="text-muted">
          by {review.user?.username} on {new Date(review.created_at).toLocaleDateString()}
        </small>
      </Card.Body>
    </Card>
  )
}
