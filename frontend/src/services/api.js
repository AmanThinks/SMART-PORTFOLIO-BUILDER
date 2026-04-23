import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000"
});

export const generateContent = () => {
  return API.post("/profile/generate-content");
};

export const validateContent = () => {
  return API.post("/profile/validate-content");
};

export const generatePortfolio = () => {
  return API.post("/profile/generate-portfolio");
};