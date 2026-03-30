import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000/api", // ❗ no trailing slash
});

export const sendMessage = async (message) => {
  try {
    const res = await API.post("/chat", { message });
    console.log(res.data); // 👈 DEBUG
    return res.data;
  } catch (err) {
    console.log(err); // 👈 DEBUG
    return { response: "Server error ❌" };
  }
};