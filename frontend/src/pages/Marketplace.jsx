
import React from "react";
import { ShoppingBasket, Search } from "lucide-react";

function Marketplace() {
  const crops = [
    { name: "Tomatoes", price: "₹25/kg", quantity: "500 kg", icon: "🍅" },
    { name: "Rice", price: "₹45/kg", quantity: "1000 kg", icon: "🌾" },
    { name: "Potatoes", price: "₹30/kg", quantity: "300 kg", icon: "🥔" },
    { name: "Onions", price: "₹35/kg", quantity: "400 kg", icon: "🧅" },
    { name: "Carrots", price: "₹40/kg", quantity: "250 kg", icon: "🥕" }
  ];

  return (
    <div className="marketplace-page">
      <h1><ShoppingBasket /> Crop Marketplace</h1>
      <p>Buy fresh crops directly from farmers.</p>

      <div className="market-search">
        <Search />
        <input type="text" placeholder="Search crops..." />
      </div>

      <div className="crop-container">
        {crops.map((crop, index) => (
          <div className="crop-card" key={index}>
            <div className="crop-icon">{crop.icon}</div>
            <h2>{crop.name}</h2>
            <p>Price: {crop.price}</p>
            <p>Available: {crop.quantity}</p>
            <button>View Details</button>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Marketplace;
