import React, { useState } from 'react';
import { Card } from '../../components/ui/Card';
import { Button } from '../../components/ui/Button';
import { Input } from '../../components/ui/Input';
import { LoadingSpinner } from '../../components/ui/LoadingSpinner';
import { useNavigate } from 'react-router-dom';
import { useInterview } from '../../context/InterviewContext';
import { startInterview, uploadResume } from '../../services/api';

export const SetupInterview = () => {
  const navigate = useNavigate();
  const { 
    candidateName, setCandidateName, 
    role, setRole, 
    resumeText, setResumeText,
    setSessionId, setCurrentQuestion, setQuestionNumber, playAudio,
    isLoading, setIsLoading, error, setError 
  } = useInterview();
  
  const [file, setFile] = useState(null);

  const handleUpload = async (e) => {
    const selectedFile = e.target.files[0];
    if (!selectedFile) return;
    setFile(selectedFile);
    try {
      setIsLoading(true);
      setError(null);
      const text = await uploadResume(selectedFile);
      setResumeText(text);
    } catch (err) {
      setError('Failed to upload resume.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleStart = async () => {
    if (!candidateName || !role) {
      setError('Please fill in Name and Role.');
      return;
    }
    
    try {
      setIsLoading(true);
      setError(null);
      const data = await startInterview(candidateName, role, resumeText);
      setSessionId(data.session_id);
      setCurrentQuestion(data.question);
      setQuestionNumber(data.question_number);
      playAudio(data.audio_base64);
      navigate('/interview');
    } catch (err) {
      setError('Failed to start interview.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center pt-16 px-4">
      <Card className="w-full max-w-xl space-y-6">
        <div className="text-center space-y-2">
          <h2 className="text-2xl font-bold text-slate-900">Configure Your Interview</h2>
          <p className="text-slate-500">Tell us about the role you are targeting.</p>
        </div>
        
        {error && <div className="p-3 bg-red-100 text-red-700 rounded-lg text-sm">{error}</div>}
        
        <div className="space-y-4">
          <Input 
            label="Your Name" 
            placeholder="e.g. John Doe" 
            value={candidateName}
            onChange={(e) => setCandidateName(e.target.value)}
          />
          <Input 
            label="Target Role" 
            placeholder="e.g. Senior Frontend Engineer" 
            value={role}
            onChange={(e) => setRole(e.target.value)}
          />
          
          <div className="flex flex-col gap-1.5 w-full">
            <label className="text-sm font-medium text-slate-700">Resume (Optional PDF)</label>
            <div className="relative border-2 border-dashed border-slate-300 rounded-xl p-8 text-center bg-slate-50 hover:bg-slate-100 transition-colors">
              <input type="file" accept=".pdf" className="absolute inset-0 w-full h-full opacity-0 cursor-pointer" onChange={handleUpload} />
              <p className="text-slate-500">{file ? file.name : 'Drag & drop your PDF resume here, or click to browse.'}</p>
            </div>
          </div>
        </div>
        
        <Button onClick={handleStart} disabled={isLoading} className="w-full text-lg mt-4">
          {isLoading ? <LoadingSpinner size={20} className="text-white" /> : 'Begin Interview'}
        </Button>
      </Card>
    </div>
  );
};
