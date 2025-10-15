import React, { useState } from "react";
import api from "../services/api";

export default function TransferOwnership() {
  const [tokenId, setTokenId] = useState("");
  const [recipient, setRecipient] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  async function handleTransfer(e) {
    e.preventDefault();
    if (!tokenId || !recipient) return alert("Provide token ID and recipient wallet address");
    setLoading(true);
    const resp = await api.transferProduct({ tokenId, recipient });
    setLoading(false);
    setResult(resp);
    if (resp && !resp.error) {
      alert("Transfer success");
    } else {
      alert("Transfer failed: " + (resp.error || JSON.stringify(resp)));
    }
  }

  return (
    <div style={{ padding: 24 }}>
      <h2>Transfer Ownership</h2>
      <form onSubmit={handleTransfer} style={{ maxWidth: 560, display: "grid", gap: 8 }}>
        <input placeholder="Token ID" value={tokenId} onChange={e => setTokenId(e.target.value)} />
        <input placeholder="Recipient wallet address" value={recipient} onChange={e => setRecipient(e.target.value)} />
        <button type="submit">{loading ? "Transferring..." : "Transfer Now"}</button>
      </form>

      {result && <pre style={{ marginTop: 12, background: "#f7fafc", padding: 12, borderRadius: 6 }}>{JSON.stringify(result, null, 2)}</pre>}
    </div>
  );
}