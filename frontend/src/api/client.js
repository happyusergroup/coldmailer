import axios from "axios";

const api = axios.create({
  baseURL: "http://79.174.13.52:8000",
});

export default api;
