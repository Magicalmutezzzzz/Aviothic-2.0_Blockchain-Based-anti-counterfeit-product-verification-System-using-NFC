# backend/models/product_model.py
"""
Product dataclass used to represent products stored in MongoDB.
"""

from dataclasses import dataclass, asdict
from typing import Dict, Any

@dataclass
class Product:
    tokenId: int
    name: str
    serial: str
    model: str
    manufactureDate: str
    owner: str
    tokenURI: str = ""
    verified: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)