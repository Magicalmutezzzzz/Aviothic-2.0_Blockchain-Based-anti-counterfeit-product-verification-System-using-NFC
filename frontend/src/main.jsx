// frontend/src/main.jsx
import React from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import App from "./App.jsx"; // make sure App.jsx exports default
import Register from "./pages/Register.jsx";
import VerifyProduct from "./pages/VerifyProduct.jsx";
import ManufacturerDashboard from "./pages/ManufacturerDashboard.jsx";
import TransferOwnership from "./pages/TransferOwnership.jsx"; // if used
import "./styles.css";

createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<App />} >
          <Route index element={<VerifyProduct/>} />
          <Route path="register" element={<Register/>} />
          <Route path="manufacturer" element={<ManufacturerDashboard/>} />
          <Route path="transfer" element={<TransferOwnership/>} />
        </Route>
      </Routes>
    </BrowserRouter>
  </React.StrictMode>
);