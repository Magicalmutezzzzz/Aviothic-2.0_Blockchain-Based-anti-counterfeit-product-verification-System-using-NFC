/**
 * Small product card to show product summary
 * Reusable component for inventory lists
 */

import React from "react";

export default function ProductCard({ product }) {
  return (
    <div className="product-card">
      <h4>{product.name}</h4>
      <p><strong>Token:</strong> {product.tokenId}</p>
      <p><strong>Serial:</strong> {product.serial}</p>
      <p><strong>Owner:</strong> {product.owner}</p>
    </div>
  );
}