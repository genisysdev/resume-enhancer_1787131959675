import axios from 'axios';

const API_URL = 'http://127.0.0.1:5000/api/auth'; // Replace with your backend URL

export const registerUser = async (email, password) => {
  const response = await axios.post(`${API_URL}/register`, { email, password });
  return response.data;
};

export const loginUser = async (email, password) => {
  const response = await axios.post(`${API_URL}/login`, { email, password });
  return response.data;
};

// You might want to add a logout function later
export const logoutUser = () => {
  localStorage.removeItem('token');
};

// Utility to get auth token
export const getAuthToken = () => {
  return localStorage.getItem('token');
};