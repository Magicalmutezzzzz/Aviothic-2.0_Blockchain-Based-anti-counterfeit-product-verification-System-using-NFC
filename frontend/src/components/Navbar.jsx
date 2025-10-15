import React from "react";
import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav style={{ padding: 12, display: "flex", gap: 12, background: "#2b2d42", color: "white" }}>
      <div style={{ fontWeight: 700 }}>ResQTech</div>
      <Link to="/manufacturer" style={{ color: "white", textDecoration: "none" }}>Manufacturer</Link>
      <Link to="/verify" style={{ color: "white", textDecoration: "none" }}>Verify</Link>
      <Link to="/transfer" style={{ color: "white", textDecoration: "none" }}>Transfer</Link>
    </nav>
  );
}
