// frontend/src/App.jsx
import React from "react";
import { Outlet, Link } from "react-router-dom";

export default function App(){
  return (
    <div>
      <header>
        <Link to="/">Verify</Link> | <Link to="/register">Register</Link> | <Link to="/manufacturer">Dashboard</Link>
      </header>
      <main>
        <Outlet />
      </main>
    </div>
  );
}