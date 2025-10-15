import pkg from "hardhat";
const { ethers } = pkg;

async function main() {
  console.log("🚀 Deploying contract...");
  const Contract = await ethers.getContractFactory("MyToken"); // <-- replace with your contract name
  const contract = await Contract.deploy();
  await contract.deployed();
  console.log(`✅ Contract deployed successfully!`);
  console.log(`📜 Address: ${contract.address}`);
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error("❌ Deployment failed:", error);
    process.exit(1);
  });
