
import React from "react";
import { Link } from "react-router-dom";

function FarmerLogin() {
  return (
    <div className="login-page">
      <div className="login-card">
        <h1>🌱 Farmer Login</h1>
        <p>Welcome back to AgriConnect AI</p>

        <form>
          <label>Mobile Number</label>
          <input
            type="tel"
            placeholder="Enter your mobile number"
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
          New farmer?{" "}
          <Link to="/farmer-register">
            Create Farmer Account
          </Link>
        </p>
      </div>
    </div>
  );
}

export default FarmerLogin;
