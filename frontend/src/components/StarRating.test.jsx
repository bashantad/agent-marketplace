import { describe, it, expect, vi } from 'vitest'
import { render, screen, fireEvent } from '@testing-library/react'
import StarRating from './StarRating'

describe('StarRating', () => {
  it('renders 5 stars', () => {
    render(<StarRating value={0} readonly />)
    const stars = screen.getAllByText('★')
    expect(stars).toHaveLength(5)
  })

  it('fills stars based on value', () => {
    render(<StarRating value={3} readonly />)
    const stars = screen.getAllByText('★')
    expect(stars[0]).toHaveClass('filled')
    expect(stars[1]).toHaveClass('filled')
    expect(stars[2]).toHaveClass('filled')
    expect(stars[3]).not.toHaveClass('filled')
    expect(stars[4]).not.toHaveClass('filled')
  })

  it('calls onChange when clicked', () => {
    const onChange = vi.fn()
    render(<StarRating value={0} onChange={onChange} />)
    const stars = screen.getAllByText('★')
    fireEvent.click(stars[3])
    expect(onChange).toHaveBeenCalledWith(4)
  })

  it('does not call onChange in readonly mode', () => {
    const onChange = vi.fn()
    render(<StarRating value={3} onChange={onChange} readonly />)
    const stars = screen.getAllByText('★')
    fireEvent.click(stars[4])
    expect(onChange).not.toHaveBeenCalled()
  })
})
