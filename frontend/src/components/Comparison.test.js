import React from 'react';
import { render, screen } from '@testing-library/react';
import Comparison from './Comparison';
import creditCardData from '../hdfc_credit_cards.json';

test('renders the comparison table with selected cards', () => {
  const selectedCards = creditCardData.slice(0, 2); // Select the first two cards for comparison
  render(<Comparison selectedCards={selectedCards} />);

  // Check that the comparison heading is rendered
  const headingElement = screen.getByText(/Comparison/i);
  expect(headingElement).toBeInTheDocument();

  // Check that the names of the selected cards are in the table headers
  selectedCards.forEach(card => {
    const cardNameElement = screen.getByText(card.name);
    expect(cardNameElement).toBeInTheDocument();
  });

  // Check for a feature from the first card
  const featureElement = screen.getByText(selectedCards[0].features[0]);
  expect(featureElement).toBeInTheDocument();
});

test('renders nothing when no cards are selected', () => {
    const { container } = render(<Comparison selectedCards={[]} />);
    expect(container.firstChild).toBeNull();
});
