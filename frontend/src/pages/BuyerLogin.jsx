
import React from "react";
import { Link } from "react-router-dom";

function BuyerLogin() {
  return (
    <div className="login-page">
      <div className="login-card">
        <h1>🛒 Buyer Login</h1>
        <p>Welcome to AgriConnect AI</p>

        <form>
          <label>Email Address</label>
          <input
            type="email"
            placeholder="Enter your email"
            required
          />

          <label>Password</label>
          <input
            type="password"
            placeholder="Enter your password"
            required
          />

          <button type="submit">Login</button>
        </form>

        <p>
          New buyer?{" "}
          <Link to="/buyer-register">
            Create Buyer Account
          </Link>
        </p>
      </div>
    </div>
  );
}

export default BuyerLogin;
