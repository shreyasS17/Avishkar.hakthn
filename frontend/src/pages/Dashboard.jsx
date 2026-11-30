
import React from "react";
import {
  LayoutDashboard,
  Users,
  ShoppingBasket,
  Gavel,
  TrendingUp
} from "lucide-react";

function Dashboard() {
  return (
    <div className="dashboard-page">
      <h1><LayoutDashboard /> AI Market Dashboard</h1>
      <p>Overview of AgriConnect AI platform activities.</p>

      <div className="dashboard-cards">
        <div className="dashboard-card">
          <Users size={35} />
          <h2>120</h2>
          <p>Registered Farmers</p>
        </div>

        <div className="dashboard-card">
          <ShoppingBasket size={35} />
          <h2>85</h2>
          <p>Crop Listings</p>
        </div>

        <div className="dashboard-card">
          <Gavel size={35} />
          <h2>32</h2>
          <p>Active Bids</p>
        </div>

        <div className="dashboard-card">
          <TrendingUp size={35} />
          <h2>₹45/kg</h2>
          <p>Sample Rice Market Price</p>
        </div>
      </div>

      <div className="dashboard-info">
        <h2>AI Market Insights</h2>
        <p>Market data and crop price predictions will appear here.</p>
      </div>
    </div>
  );
}

export default Dashboard;
