import React, { useState } from 'react';
import creditCardData from '../hdfc_credit_cards.json';
import Comparison from './Comparison';

const CreditCardList = () => {
  const [selectedCards, setSelectedCards] = useState([]);

  const handleSelectCard = (card, isSelected) => {
    if (isSelected) {
      setSelectedCards([...selectedCards, card]);
    } else {
      setSelectedCards(selectedCards.filter((c) => c.name !== card.name));
    }
  };

  return (
    <div>
      <div className="credit-card-list">
        <h1>HDFC Credit Cards</h1>
        {creditCardData.map((card, index) => (
          <div key={index} className="credit-card">
            <input
              type="checkbox"
              onChange={(e) => handleSelectCard(card, e.target.checked)}
            />
            <h2>{card.name}</h2>
            <p>{card.description}</p>
            <img src={card.image_url} alt={card.name} style={{ maxWidth: '200px' }} />
            <h3>Features:</h3>
            <ul>
              {card.features.map((feature, i) => (
                <li key={i}>{feature}</li>
              ))}
            </ul>
            <a href={card.know_more_url} target="_blank" rel="noopener noreferrer">
              Know More
            </a>
          </div>
        ))}
      </div>
      {selectedCards.length > 0 && <Comparison selectedCards={selectedCards} />}
    </div>
  );
};

export default CreditCardList;
