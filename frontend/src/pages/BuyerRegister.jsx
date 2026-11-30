
import React, { useState } from "react";
import {
  User,
  Phone,
  Mail,
  MapPin,
  Lock,
  ShoppingBag
} from "lucide-react";

import "./BuyerRegister.css";

function BuyerRegister() {
  const [formData, setFormData] = useState({
    name: "",
    phone: "",
    email: "",
    business: "",
    location: "",
    password: "",
    confirmPassword: ""
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    if (!/^[0-9]{10}$/.test(formData.phone)) {
      alert("Enter a valid 10-digit phone number!");
      return;
    }

    if (formData.password !== formData.confirmPassword) {
      alert("Passwords do not match!");
      return;
    }

    alert("Buyer registration successful!");

    console.log("Buyer Details:", formData);

    setFormData({
      name: "",
      phone: "",
      email: "",
      business: "",
      location: "",
      password: "",
      confirmPassword: ""
    });
  };

  return (
    <div className="buyer-register-page">

      <div className="buyer-register-card">

        <div className="buyer-register-icon">
          <ShoppingBag size={35} />
        </div>

        <h1>Buyer Registration</h1>

        <p>Create your AgriConnect buyer account</p>

        <form onSubmit={handleSubmit}>

          <div className="buyer-register-input">
            <User size={19} />
            <input
              type="text"
              name="name"
              placeholder="Full Name"
              value={formData.name}
              onChange={handleChange}
              required
            />
          </div>

          <div className="buyer-register-input">
            <Phone size={19} />
            <input
              type="tel"
              name="phone"
              placeholder="10-digit Phone Number"
              value={formData.phone}
              onChange={handleChange}
              maxLength="10"
              required
            />
          </div>

          <div className="buyer-register-input">
            <Mail size={19} />
            <input
              type="email"
              name="email"
              placeholder="Email Address"
              value={formData.email}
              onChange={handleChange}
              required
            />
          </div>

          <div className="buyer-register-input">
            <ShoppingBag size={19} />
            <input
              type="text"
              name="business"
              placeholder="Business / Shop Name"
              value={formData.business}
              onChange={handleChange}
              required
            />
          </div>

          <div className="buyer-register-input">
            <MapPin size={19} />
            <input
              type="text"
              name="location"
              placeholder="Business Location"
              value={formData.location}
              onChange={handleChange}
              required
            />
          </div>

          <div className="buyer-register-input">
            <Lock size={19} />
            <input
              type="password"
              name="password"
              placeholder="Create Password"
              value={formData.password}
              onChange={handleChange}
              minLength="8"
              required
            />
          </div>

          <div className="buyer-register-input">
            <Lock size={19} />
            <input
              type="password"
              name="confirmPassword"
              placeholder="Confirm Password"
              value={formData.confirmPassword}
              onChange={handleChange}
              minLength="8"
              required
            />
          </div>

          <button
            type="submit"
            className="buyer-register-button"
          >
            Create Buyer Account
          </button>

        </form>

      </div>

    </div>
  );
}

export default BuyerRegister;
