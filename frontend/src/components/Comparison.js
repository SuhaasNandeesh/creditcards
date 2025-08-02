import React from 'react';

const Comparison = ({ selectedCards }) => {
  if (selectedCards.length === 0) {
    return null;
  }

  // Get all unique features from the selected cards
  const allFeatures = selectedCards.reduce((features, card) => {
    card.features.forEach((feature) => {
      if (!features.includes(feature)) {
        features.push(feature);
      }
    });
    return features;
  }, []);

  return (
    <div className="comparison-table">
      <h2>Comparison</h2>
      <table border="1" cellPadding="10" cellSpacing="0" style={{ width: '100%', borderCollapse: 'collapse' }}>
        <thead>
          <tr>
            <th>Feature</th>
            {selectedCards.map((card) => (
              <th key={card.name}>{card.name}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Description</strong></td>
            {selectedCards.map((card) => (
              <td key={card.name}>{card.description}</td>
            ))}
          </tr>
          <tr>
            <td><strong>Image</strong></td>
            {selectedCards.map((card) => (
              <td key={card.name}>
                <img src={card.image_url} alt={card.name} style={{ maxWidth: '150px' }} />
              </td>
            ))}
          </tr>
          {allFeatures.map((feature, index) => (
            <tr key={index}>
              <td>{feature}</td>
              {selectedCards.map((card) => (
                <td key={card.name}>
                  {card.features.includes(feature) ? '✔️' : '❌'}
                </td>
              ))}
            </tr>
          ))}
          <tr>
            <td><strong>Know More</strong></td>
            {selectedCards.map((card) => (
                <td key={card.name}>
                    <a href={card.know_more_url} target="_blank" rel="noopener noreferrer">
                        Link
                    </a>
                </td>
            ))}
          </tr>
        </tbody>
      </table>
    </div>
  );
};

export default Comparison;
