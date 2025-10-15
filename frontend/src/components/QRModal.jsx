/**
 * QRModal.jsx
 * - If `onClose` is provided, component renders as a modal with a close button.
 * - If only `value` or `tokenId` is provided, renders an inline QR block.
 * - Uses react-qr-code (already installed in your project).
 */

import React from "react";
import QRCode from "react-qr-code";

export default function QRModal({ tokenId, value, onClose }) {
  // Compose QR value: explicit `value` prop > tokenId -> build URL > null
  const qrValue =
    value || (tokenId ? `${window.location.origin}/verify?token=${tokenId}` : null);

  if (!qrValue) return null;

  const content = (
    <div
      style={{
        padding: 12,
        background: "#fff",
        borderRadius: 8,
        display: "inline-block",
        boxShadow: "0 6px 18px rgba(0,0,0,0.08)",
      }}
    >
      <QRCode value={String(qrValue)} size={120} />
    </div>
  );

  // If onClose provided, render as centered modal
  if (typeof onClose === "function") {
    return (
      <div
        className="qr-modal-backdrop"
        style={{
          position: "fixed",
          inset: 0,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          background: "rgba(0,0,0,0.4)",
          zIndex: 9999,
        }}
        onClick={onClose}
      >
        <div
          onClick={(e) => e.stopPropagation()}
          style={{
            background: "#f9fafb",
            padding: 20,
            borderRadius: 12,
            boxShadow: "0 10px 30px rgba(0,0,0,0.2)",
            textAlign: "center",
          }}
        >
          <button
            onClick={onClose}
            style={{
              border: "none",
              background: "#2d3748",
              color: "#fff",
              padding: "6px 12px",
              borderRadius: 8,
              cursor: "pointer",
              marginBottom: 12,
            }}
          >
            Close
          </button>
          <div style={{ marginTop: 8 }}>{content}</div>
          <div style={{ marginTop: 8, fontSize: 13, color: "#374151" }}>
            {String(qrValue)}
          </div>
        </div>
      </div>
    );
  }

  // Inline mode
  return content;
}
