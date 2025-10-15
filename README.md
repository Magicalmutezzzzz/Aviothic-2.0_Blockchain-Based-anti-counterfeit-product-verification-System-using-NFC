# 🔗 Blockchain-Based NFC Product Verification System  
### 🚀 Developed by Team **ResQTech** | For **Aviothic 2.0 Hackathon**

![GitHub last commit](https://img.shields.io/github/last-commit/Magicalmutezzzzz/blockchain-nfc-verification-system)
![GitHub repo size](https://img.shields.io/github/repo-size/Magicalmutezzzzz/blockchain-nfc-verification-system)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Built with Hardhat](https://img.shields.io/badge/Built%20with-Hardhat-yellow)
![Frontend](https://img.shields.io/badge/Frontend-React%20%2B%20Vite-blue)
![Backend](https://img.shields.io/badge/Backend-Flask%20API-orange)
![Blockchain](https://img.shields.io/badge/Blockchain-Ethereum%20Testnet-green)

---

## 🧠 Overview

**ResQTech** is a **Blockchain-based Anti-Counterfeit Product Verification System** that enables manufacturers and consumers to authenticate physical products using **NFC tags** linked to **NFTs (non-fungible tokens)** on the blockchain.

Each product registered by a manufacturer is assigned a **unique Token ID**, stored immutably on the blockchain.  
Consumers can scan or enter this Token ID to verify the product’s authenticity in real time.

> ⚡ The project integrates **Flask + Web3.py backend** with a **React (Vite)** frontend, ensuring end-to-end verification through blockchain and NFC.

---

## 🏗️ Tech Stack

| Layer | Technology | Purpose |
|-------|-------------|----------|
| 🌐 Frontend | **React (Vite)** | User Interface |
| 🧠 Backend | **Flask (Python)** | API Server & Blockchain bridge |
| ⛓ Blockchain | **Ethereum + Hardhat** | Smart contract for product registration |
| 🧩 Web3 Library | **web3.py** | Interacting with Ethereum from Python |
| 🧰 Database | In-memory / MongoDB-ready | Product storage (optional persistent layer) |
| 💳 NFC / QR | NFC Tag / QR Generator | Product token link and scanning |
| 🎨 Styling | Tailwind + Custom CSS | Responsive UI and modern dashboard |

---

## 🔍 Features

✅ **Manufacturer Dashboard** – Register products with serials, model, date, and color.  
✅ **Smart Contract Integration** – Mint NFTs for each product on blockchain.  
✅ **Product Verification Page** – Verify authenticity by Token ID or NFC scan.  
✅ **QR Code & JSON Copy** – Quickly share or scan product verification details.  
✅ **Responsive Design** – Built with modern UI/UX.  
✅ **RESTful Flask Backend** – Handles blockchain + data interaction.  
✅ **Modular Structure** – Separated frontend, backend, and contract layers.  

---

## 📁 Folder Structure
blockchain-nfc-verification-system/
│
├── backend/                 # Flask backend
│   ├── app.py               # Main Flask app
│   ├── routes/              # All API endpoints
│   │   ├── products.py
│   │   └── verify.py
│   ├── services/            # Utility services
│   │   ├── blockchain.py
│   │   └── database.py
│   ├── venv/                # Python virtual environment
│   └── requirements.txt
│
├── contracts/               # Solidity contracts
│   ├── MyToken.sol
│   └── artifacts/
│
├── frontend/                # React + Vite frontend
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Verify.jsx
│   │   │   └── Dashboard.jsx
│   │   ├── services/api.js
│   │   └── styles/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
└── README.md

---

## ⚙️ Installation & Setup

### 🧩 Step 1: Clone Repository
```bash
git clone https://github.com/Magicalmutezzzzz/blockchain-nfc-verification-system.git
cd blockchain-nfc-verification-system

cd backend
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the Flask app
python app.py

cd ../
npx hardhat compile
npx hardhat node
npx hardhat run scripts/deploy.cjs --network localhost

CONTRACT_ADDRESS=0xYourDeployedContractAddress

cd frontend
npm install
npm run dev

// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";

contract MyToken is ERC721 {
    uint public nextTokenId;
    address public admin;

    constructor() ERC721("ResQTechNFT", "RQT") {
        admin = msg.sender;
    }

    function mint(address to) external {
        require(msg.sender == admin, "only admin");
        _safeMint(to, nextTokenId);
        nextTokenId++;
    }
}

FLASK_ENV=development
CONTRACT_ADDRESS=0xYourDeployedContractAddress
INFURA_URL=https://sepolia.infura.io/v3/<your-infura-project-id>
PRIVATE_KEY=your_private_key


---

💡 Future Enhancements
	•	🔗 Persistent storage using MongoDB
	•	📱 NFC Tag Writer integration
	•	🧬 On-chain metadata storage (IPFS / Pinata)
	•	🧾 Downloadable authenticity certificate (PDF/QR)
	•	🧠 AI-based counterfeit detection analytics


🤝 Contributors

Name                                    Role
Karamveer Singh                         Team Lead, Full Stack Dev
Shrey Shukla                            Presentation Designing
Naitk Gupta                             UI/UX & Integration in ppt
Ashish Gupta                            IoT NFC ,NFC Reader and writer Provider


🪄 Acknowledgments
	•	Hardhat – Ethereum development framework
	•	OpenZeppelin – Secure Solidity contracts
	•	Flask – Python micro framework
	•	React + Vite – Modern frontend stack

⸻

📝 License

This project is licensed under the MIT License — feel free to use, modify, and distribute with attribution.

⸻

⭐ If you find this project helpful, give it a Star on GitHub!

ResQTech: Bridging trust between manufacturers and consumers through blockchain.
CHAIN_ID=11155111

VITE_API_URL=http://127.0.0.1:5000

---

## 📂 Next Step

To add this to your repo:
```bash
cd "/Users/karamveersingh/Documents/Data/Aviothic 2.0/blockchain-nfc-verification-system"
git add README.md
git commit -m "Added professional README with project overview"
git push origin main
