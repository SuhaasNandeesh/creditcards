import React from 'react';
import { render, screen } from '@testing-library/react';
import CreditCardList from './CreditCardList';
import creditCardData from '../hdfc_credit_cards.json';

test('renders the list of credit cards', () => {
  render(<CreditCardList />);

  // Check that the main heading is rendered
  const headingElement = screen.getByText(/HDFC Credit Cards/i);
  expect(headingElement).toBeInTheDocument();

  // Check that all cards are rendered
  creditCardData.forEach(card => {
    const cardNameElement = screen.getByText(card.name);
    expect(cardNameElement).toBeInTheDocument();
  });
});
