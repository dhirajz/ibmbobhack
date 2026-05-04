import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

/**
 * Create a new viva session
 * @param {Object} data - Session creation data
 * @returns {Promise} Session details with first question
 */
export const createSession = async (data) => {
  const response = await api.post('/sessions', data);
  return response.data;
};

/**
 * Submit an answer to a question
 * @param {string} sessionId - Session identifier
 * @param {Object} data - Answer data
 * @returns {Promise} Evaluation and next question
 */
export const submitAnswer = async (sessionId, data) => {
  const response = await api.post(`/sessions/${sessionId}/answers`, data);
  return response.data;
};

/**
 * Get session details
 * @param {string} sessionId - Session identifier
 * @returns {Promise} Complete session information
 */
export const getSession = async (sessionId) => {
  const response = await api.get(`/sessions/${sessionId}`);
  return response.data;
};

/**
 * Get final results for a session
 * @param {string} sessionId - Session identifier
 * @returns {Promise} Final score and detailed feedback
 */
export const getResults = async (sessionId) => {
  const response = await api.get(`/sessions/${sessionId}/results`);
  return response.data;
};

/**
 * Get list of available topics
 * @returns {Promise} List of topics
 */
export const getTopics = async () => {
  const response = await api.get('/topics');
  return response.data;
};

/**
 * Health check
 * @returns {Promise} Health status
 */
export const healthCheck = async () => {
  const response = await api.get('/health');
  return response.data;
};

export default api;

// Made with Bob
