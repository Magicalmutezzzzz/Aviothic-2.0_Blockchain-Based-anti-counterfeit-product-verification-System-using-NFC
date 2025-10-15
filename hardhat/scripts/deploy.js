async function main() {
  const [deployer] = await ethers.getSigners();
  console.log("Deploying from:", deployer.address);

  const TestNFT = await ethers.getContractFactory("TestNFT");
  const nft = await TestNFT.deploy();
  await nft.deployed();

  console.log("Contract deployed to:", nft.address);

  const fs = require("fs");
  const path = require("path");
  const outDir = path.join(__dirname, "..", "contracts");
  if (!fs.existsSync(outDir)) fs.mkdirSync(outDir);
  const abi = JSON.stringify(require("../artifacts/contracts/TestNFT.sol/TestNFT.json").abi, null, 2);
  fs.writeFileSync(path.join(outDir, "abi.json"), abi);
  fs.writeFileSync(path.join(outDir, "address.txt"), nft.address);

  console.log("ABI saved to contracts/abi.json and address saved to contracts/address.txt");
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});