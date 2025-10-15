import axios from "axios";

const API_BASE = import.meta.env.VITE_API_BASE || "http://127.0.0.1:5000";

export default {
  verifyProduct: async (tokenId) => {
    try {
      const res = await axios.get(`${API_BASE}/verify/${encodeURIComponent(tokenId)}`);
      return res.data;
    } catch (err) {
      return { error: err.response?.data?.message || err.message || "Network error" };
    }
  },
};
