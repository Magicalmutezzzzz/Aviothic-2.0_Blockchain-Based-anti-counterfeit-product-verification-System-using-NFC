import React, { useState } from "react";
import api from "../services/api";

export default function Register() {
  const [form, setForm] = useState({ tokenId: "", serial: "", manufacturer: "", metadata: "" });
  const [loading, setLoading] = useState(false);
  const [resp, setResp] = useState(null);

  async function handleSubmit(e) {
    e.preventDefault();
    setResp(null);
    setLoading(true);
    const data = {
      tokenId: form.tokenId,
      serial: form.serial,
      manufacturer: form.manufacturer,
      metadata: form.metadata ? JSON.parse(form.metadata) : {}
    };
    const r = await api.registerProduct(data);
    setLoading(false);
    setResp(r);
  }

  return (
    <div style={{ maxWidth: 720 }}>
      <h2>Register product</h2>
      <form onSubmit={handleSubmit} style={{ display: "grid", gap: 8 }}>
        <input placeholder="Token ID" value={form.tokenId} onChange={(e) => setForm({ ...form, tokenId: e.target.value })} />
        <input placeholder="Serial" value={form.serial} onChange={(e) => setForm({ ...form, serial: e.target.value })} />
        <input placeholder="Manufacturer" value={form.manufacturer} onChange={(e) => setForm({ ...form, manufacturer: e.target.value })} />
        <textarea placeholder='Metadata as JSON (e.g. {"color":"red"})' rows={6} value={form.metadata} onChange={(e) => setForm({ ...form, metadata: e.target.value })} />
        <div>
          <button disabled={loading}>{loading ? "Registering..." : "Register"}</button>
        </div>
      </form>

      {resp && (
        <pre style={{ background: "#f7f7f7", padding: 12, borderRadius: 6, whiteSpace: "pre-wrap", marginTop: 12 }}>
          {resp.error ? `Error: ${resp.error}` : JSON.stringify(resp, null, 2)}
        </pre>
      )}
    </div>
  );
}