
import React from "react";
import { BrowserRouter, Routes, Route, Link } from "react-router-dom";

import {
  Sprout,
  Home,
  ShoppingBasket,
  Gavel,
  Info,
  Phone,
  User,
  Search,
  ArrowRight
} from "lucide-react";

import "./App.css";

import FarmerLogin from "./pages/FarmerLogin";
import BuyerLogin from "./pages/BuyerLogin";
import Marketplace from "./pages/Marketplace";
import Bidding from "./pages/Bidding";
import Rewards from "./pages/Rewards";
import Dashboard from "./pages/Dashboard";
import FarmerRegister from "./pages/FarmerRegister";
import BuyerRegister from "./pages/BuyerRegister";

function HomePage() {
  return (
    <div className="app">

      <nav className="navbar">
        <div className="logo">
          <Sprout size={35} />
          <span>AgriConnect <small>AI</small></span>
        </div>

        <div className="nav-links">
          <Link to="/"><Home size={17}/> Home</Link>
          <a href="#about"><Info size={17}/> About</a>
          <Link to="/marketplace"><ShoppingBasket size={17}/> Marketplace</Link>
          <Link to="/bidding"><Gavel size={17}/> Bidding</Link>
          <a href="#contact"><Phone size={17}/> Contact</a>
          <Link to="/rewards">Rewards</Link>
          <Link to="/dashboard">Dashboard</Link>
        </div>

        <div className="nav-buttons">
          <Link to="/farmer-login">
            <button className="farmer-btn">
              <User size={16}/> Farmer Login
            </button>
          </Link>

          <Link to="/buyer-login">
            <button className="buyer-btn">Buyer Login</button>
          </Link>
        </div>
      </nav>

      <section className="hero" id="home">
        <div className="hero-content">

          <span className="welcome">
            Welcome to AgriConnect AI
          </span>

          <h1>
            Connecting Farmers
            <br/>
            <span>Directly to Buyers</span>
          </h1>

          <p>
            Empowering farmers with intelligent technology,
            transparent bidding and better market opportunities.
            Sell your crops directly and receive competitive prices.
          </p>

          <div className="hero-buttons">
            <Link to="/marketplace">
              <button className="explore-btn">
                Explore Marketplace <ArrowRight size={18}/>
              </button>
            </Link>

            <a href="#about">
              <button className="learn-btn">Learn More</button>
            </a>
          </div>

          {/* NEW REGISTRATION BUTTONS */}
          <div className="hero-buttons">
            <Link to="/farmer-register">
              <button className="farmer-btn">
                <User size={16}/> Farmer Registration
              </button>
            </Link>

            <Link to="/buyer-register">
              <button className="buyer-btn">
                Buyer Registration
              </button>
            </Link>
          </div>

        </div>
      </section>

      <section className="features" id="about">
        <h2>Our Platform Features</h2>

        <p className="section-description">
          Smart solutions for modern agriculture
        </p>

        <div className="feature-container">

          <Link to="/marketplace" className="feature-card">
            <ShoppingBasket size={40}/>
            <h3>Farmer Marketplace</h3>
            <p>Connect farmers directly with buyers.</p>
          </Link>

          <Link to="/bidding" className="feature-card">
            <Gavel size={40}/>
            <h3>Live Bidding</h3>
            <p>Receive competitive bids for your crops.</p>
          </Link>

          <Link to="/rewards" className="feature-card">
            <Sprout size={40}/>
            <h3>Farmer Rewards</h3>
            <p>Earn points through successful transactions.</p>
          </Link>

          <Link to="/dashboard" className="feature-card">
            <Search size={40}/>
            <h3>Market Intelligence</h3>
            <p>Explore crop prices and market opportunities.</p>
          </Link>

        </div>
      </section>

      <footer id="contact">
        <h3>AgriConnect AI</h3>
        <p>Empowering Farmers Through Technology</p>
        <p>© 2026 AgriConnect AI. All Rights Reserved.</p>
      </footer>

    </div>
  );
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/farmer-login" element={<FarmerLogin />} />
        <Route path="/buyer-login" element={<BuyerLogin />} />
        <Route path="/farmer-register" element={<FarmerRegister />} />
        <Route path="/buyer-register" element={<BuyerRegister />} />
        <Route path="/marketplace" element={<Marketplace />} />
        <Route path="/bidding" element={<Bidding />} />
        <Route path="/rewards" element={<Rewards />} />
        <Route path="/dashboard" element={<Dashboard />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
