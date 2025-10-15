/**
 * Simple web3 helper for MetaMask connection and minimal contract calls.
 * We use ethers.js for clean developer experience.
 *
 * Add more functions here (minting via wallet, reading tokenURI, etc.)
 */

import { ethers } from "ethers";

// Example: get provider + signer from MetaMask
export async function connectWallet() {
  if (!window.ethereum) throw new Error("MetaMask not found");
  await window.ethereum.request({ method: "eth_requestAccounts" });
  const provider = new ethers.BrowserProvider(window.ethereum);
  const signer = await provider.getSigner();
  const address = await signer.getAddress();
  return { provider, signer, address };
}