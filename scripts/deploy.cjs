// scripts/deploy.cjs
const hre = require("hardhat");

async function main() {
  const name = process.env.CONTRACT_NAME || "MyToken"; // default
  console.log("🚀 Deploying contract:", name);

  if (!hre.ethers) {
    throw new Error("ethers not available on Hardhat runtime. Make sure hardhat-ethers plugin is installed.");
  }

  const Factory = await hre.ethers.getContractFactory(name);
  const contract = await Factory.deploy(); // update if constructor args needed
  await contract.deployed();

  console.log(`✅ Deployed ${name} at: ${contract.address}`);
}

main()
  .then(() => process.exit(0))
  .catch((err) => {
    console.error("❌ Deployment failed:", err);
    process.exit(1);
  });