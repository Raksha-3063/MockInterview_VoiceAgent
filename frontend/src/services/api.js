import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
});

export const checkHealth = async () => {
  const response = await api.get('/health');
  return response.data;
};

export const uploadResume = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  const response = await api.post('/interview/upload-resume', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  });
  return response.data.resume_text;
};

export const startInterview = async (name, role, resumeText) => {
  const formData = new FormData();
  formData.append('candidate_name', name);
  formData.append('role', role);
  if (resumeText) formData.append('resume_text', resumeText);
  
  const response = await api.post('/interview/start', formData);
  return response.data;
};

export const submitAnswer = async (sessionId, audioBlob) => {
  const formData = new FormData();
  formData.append('session_id', sessionId);
  formData.append('audio_file', audioBlob, 'answer.wav');
  
  const response = await api.post('/interview/answer', formData);
  return response.data;
};

export const getReport = async (sessionId) => {
  const response = await api.get(`/interview/report/${sessionId}`);
  return response.data.report_markdown;
};
