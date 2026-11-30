
import React from "react";
import { Gavel } from "lucide-react";

function Bidding() {
  const bids = [
    { crop: "Tomatoes", farmer: "Ravi", price: "₹25/kg", status: "Open" },
    { crop: "Rice", farmer: "Kumar", price: "₹45/kg", status: "Open" },
    { crop: "Onions", farmer: "Manju", price: "₹35/kg", status: "Open" }
  ];

  return (
    <div className="bidding-page">
      <h1><Gavel /> Live Crop Bidding</h1>
      <p>Buyers can place competitive bids on farmer products.</p>

      <div className="bid-container">
        {bids.map((bid, index) => (
          <div className="bid-card" key={index}>
            <h2>{bid.crop}</h2>
            <p>Farmer: {bid.farmer}</p>
            <p>Starting Price: {bid.price}</p>
            <span>{bid.status}</span>
            <button>Place Bid</button>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Bidding;
