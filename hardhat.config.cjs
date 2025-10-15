// hardhat.config.cjs
require("@nomicfoundation/hardhat-ethers"); // <-- make sure plugin is required

/** @type import('hardhat/config').HardhatUserConfig */
module.exports = {
  solidity: "0.8.24",
  networks: {
    hardhat: { chainId: 1337 },
    localhost: { url: "http://127.0.0.1:8545" } // used by --network localhost
  }
};