
import React from "react";
import { Gift, Star, Trophy } from "lucide-react";

function Rewards() {
  return (
    <div className="rewards-page">
      <h1><Gift /> Farmer Rewards</h1>
      <p>Earn reward points through successful crop sales.</p>

      <div className="reward-card">
        <Star size={45} />
        <h2>Your Reward Points</h2>
        <h1>250 Points</h1>
        <p>Keep selling crops and earn more points!</p>
      </div>

      <div className="reward-info">
        <Trophy size={35} />
        <h2>Reward Benefits</h2>
        <p>Earn points for every successful transaction.</p>
        <p>Build your farmer reward history.</p>
        <p>Use eligible points for platform benefits.</p>
      </div>
    </div>
  );
}

export default Rewards;
