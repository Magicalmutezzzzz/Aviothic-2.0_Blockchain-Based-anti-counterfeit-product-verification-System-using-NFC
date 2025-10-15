import React, { useState } from "react";
import api from "../services/api";

export default function Verify() {
  const [tokenId, setTokenId] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  async function handleVerify(e) {
    e.preventDefault();
    setResult(null);
    if (!tokenId) return setResult({ error: "Enter a token id" });
    setLoading(true);
    const res = await api.verifyProduct(tokenId);
    setLoading(false);
    setResult(res);
  }

  return (
    <div style={{ maxWidth: 720 }}>
      <h2>Verify product</h2>
      <form onSubmit={handleVerify} style={{ display: "flex", gap: 8, marginBottom: 12 }}>
        <input
          value={tokenId}
          onChange={(e) => setTokenId(e.target.value)}
          placeholder="Token ID (e.g. 123)"
          style={{ flex: 1, padding: "8px 10px" }}
        />
        <button disabled={loading} style={{ padding: "8px 12px" }}>
          {loading ? "Checking..." : "Verify"}
        </button>
      </form>

      {result && (
        <pre style={{ background: "#f7f7f7", padding: 12, borderRadius: 6, whiteSpace: "pre-wrap" }}>
          {result.error ? `Error: ${result.error}` : JSON.stringify(result, null, 2)}
        </pre>
      )}
    </div>
  );
}
