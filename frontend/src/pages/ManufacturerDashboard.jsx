import React, { useEffect, useState } from "react";
import api from "../services/api";
import QRCode from "react-qr-code";

export default function ManufacturerDashboard() {
  const [form, setForm] = useState({
    name: "",
    serial: "",
    model: "",
    type: "",
    color: "",
    manufacture_date: "",
  });
  const [loading, setLoading] = useState(false);
  const [inventory, setInventory] = useState([]);

  // Fetch inventory list (assumes backend provides GET /products)
  async function fetchInventory() {
    try {
      const res = await fetch("http://127.0.0.1:5000/products");
      if (res.ok) {
        const data = await res.json();
        setInventory(data);
      }
    } catch (err) {
      console.error("Failed to fetch inventory", err);
    }
  }

  useEffect(() => {
    fetchInventory();
  }, []);

  async function handleRegister(e) {
    e.preventDefault();
    setLoading(true);
    const resp = await api.registerProduct(form);
    setLoading(false);
    if (resp && !resp.error) {
      alert("Product registered! Token ID: " + (resp.tokenId || resp.token_id || ""));
      setForm({ name: "", serial: "", model: "", type: "", color: "", manufacture_date: "" });
      fetchInventory();
    } else {
      alert("Registration error: " + (resp.error || JSON.stringify(resp)));
    }
  }

  // Demo autofill
  function autofill() {
    setForm({
      name: "demo product",
      serial: Math.floor(Math.random() * 9000 + 1000).toString(),
      model: "demo-1",
      type: "phone",
      color: "black",
      manufacture_date: new Date().toISOString().slice(0, 10),
    });
  }

  return (
    <div style={{ padding: 24 }}>
      <h2>Manufacturer Dashboard</h2>

      <form onSubmit={handleRegister} style={{ maxWidth: 640 }}>
        <button type="button" onClick={autofill} style={{ marginBottom: 12 }}>
          Autofill Demo Data
        </button>

        <div style={{ display: "grid", gap: 8 }}>
          <input placeholder="Product Name" value={form.name} onChange={e => setForm({...form,name:e.target.value})}/>
          <input placeholder="Serial Number" value={form.serial} onChange={e => setForm({...form,serial:e.target.value})}/>
          <input placeholder="Model Number" value={form.model} onChange={e => setForm({...form,model:e.target.value})}/>
          <input placeholder="Product Type" value={form.type} onChange={e => setForm({...form,type:e.target.value})}/>
          <input placeholder="Color" value={form.color} onChange={e => setForm({...form,color:e.target.value})}/>
          <input type="date" placeholder="Manufacture date" value={form.manufacture_date} onChange={e => setForm({...form,manufacture_date:e.target.value})}/>
          <button type="submit" style={{ padding: "8px 16px" }}>{loading ? "Registering..." : "Register Product"}</button>
        </div>
      </form>

      <section style={{ marginTop: 24 }}>
        <h3>Your Inventory</h3>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit,minmax(250px,1fr))", gap: 12 }}>
          {inventory && inventory.length ? inventory.map(p => (
            <div key={p.tokenId || p.token_id || p._id} style={{ padding: 12, borderRadius: 8, background: "#fff", boxShadow: "0 2px 8px rgba(0,0,0,0.06)" }}>
              <strong>{p.name}</strong>
              <div>Token ID: {p.tokenId || p.token_id}</div>
              <div>Serial: {p.serial}</div>
              <div>Model: {p.model}</div>
              { (p.tokenId || p.token_id) && <div style={{ marginTop: 8 }}><QRCode value={String(p.tokenId || p.token_id)} size={80} /></div> }
            </div>
          )) : <div>No inventory found (or backend doesn't support GET /products).</div>}
        </div>
      </section>
    </div>
  );
}