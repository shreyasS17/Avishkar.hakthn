
import React, { useState } from "react";
import { User, Phone, Mail, MapPin, Lock, Sprout } from "lucide-react";
import "./FarmerRegister.css";

function FarmerRegister() {
  const [formData, setFormData] = useState({
    name: "",
    phone: "",
    email: "",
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

    if (formData.password !== formData.confirmPassword) {
      alert("Passwords do not match!");
      return;
    }

    if (!/^[0-9]{10}$/.test(formData.phone)) {
      alert("Enter a valid 10-digit phone number!");
      return;
    }

    alert("Farmer registration successful!");

    console.log("Farmer Details:", formData);

    setFormData({
      name: "",
      phone: "",
      email: "",
      location: "",
      password: "",
      confirmPassword: ""
    });
  };

  return (
    <div className="farmer-register-page">
      <div className="farmer-register-card">

        <div className="register-icon">
          <Sprout size={35} />
        </div>

        <h1>Farmer Registration</h1>

        <p>Create your AgriConnect account</p>

        <form onSubmit={handleSubmit}>

          <div className="register-input">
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

          <div className="register-input">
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

          <div className="register-input">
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

          <div className="register-input">
            <MapPin size={19} />
            <input
              type="text"
              name="location"
              placeholder="Village / City"
              value={formData.location}
              onChange={handleChange}
              required
            />
          </div>

          <div className="register-input">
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

          <div className="register-input">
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

          <button type="submit" className="register-button">
            Create Farmer Account
          </button>

        </form>

      </div>
    </div>
  );
}

export default FarmerRegister;
