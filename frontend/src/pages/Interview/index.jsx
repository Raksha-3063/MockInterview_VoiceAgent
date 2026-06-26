import React, { useState, useRef } from 'react';
import { Card } from '../../components/ui/Card';
import { Button } from '../../components/ui/Button';
import { Mic, Square } from 'lucide-react';
import { LoadingSpinner } from '../../components/ui/LoadingSpinner';
import { useNavigate } from 'react-router-dom';
import { useInterview } from '../../context/InterviewContext';
import { submitAnswer, getReport } from '../../services/api';

export const VoiceInterview = () => {
  const navigate = useNavigate();
  const { 
    sessionId, currentQuestion, setCurrentQuestion, 
    questionNumber, setQuestionNumber, maxQuestions,
    playAudio, isLoading, setIsLoading, error, setError,
    setReportMarkdown
  } = useInterview();
  
  const [isRecording, setIsRecording] = useState(false);
  const mediaRecorder = useRef(null);
  const audioChunks = useRef([]);

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      mediaRecorder.current = new MediaRecorder(stream);
      
      mediaRecorder.current.ondataavailable = (event) => {
        if (event.data.size > 0) {
          audioChunks.current.push(event.data);
        }
      };
      
      mediaRecorder.current.onstop = async () => {
        const audioBlob = new Blob(audioChunks.current, { type: 'audio/wav' });
        audioChunks.current = [];
        await handleSubmission(audioBlob);
      };
      
      mediaRecorder.current.start();
      setIsRecording(true);
      setError(null);
    } catch (err) {
      setError('Microphone access denied or error occurred.');
    }
  };

  const stopRecording = () => {
    if (mediaRecorder.current && isRecording) {
      mediaRecorder.current.stop();
      mediaRecorder.current.stream.getTracks().forEach(track => track.stop());
      setIsRecording(false);
    }
  };

  const handleSubmission = async (audioBlob) => {
    try {
      setIsLoading(true);
      const data = await submitAnswer(sessionId, audioBlob);
      
      if (data.is_complete) {
        await finishInterview();
      } else {
        setCurrentQuestion(data.next_question);
        setQuestionNumber(data.question_number);
        playAudio(data.audio_base64);
      }
    } catch (err) {
      setError('Failed to submit answer.');
    } finally {
      setIsLoading(false);
    }
  };

  const finishInterview = async () => {
    try {
      setIsLoading(true);
      const markdown = await getReport(sessionId);
      setReportMarkdown(markdown);
      navigate('/report');
    } catch (err) {
      setError('Failed to generate report.');
    } finally {
      setIsLoading(false);
    }
  };

  if (!sessionId) {
    return <div className="p-8 text-center"><p>No active session. Please start from setup.</p><Button onClick={() => navigate('/setup')} className="mt-4">Go Setup</Button></div>;
  }

  return (
    <div className="min-h-screen flex flex-col items-center justify-center pt-16 px-4">
      <div className="w-full max-w-3xl space-y-8">
        
        {error && <div className="p-3 bg-red-100 text-red-700 rounded-lg text-sm text-center">{error}</div>}

        <div className="flex items-center justify-between">
          <div className="flex gap-2">
            {Array.from({ length: maxQuestions }).map((_, i) => (
              <div key={i} className={`h-2 w-16 rounded-full ${i < questionNumber ? 'bg-brand-600' : 'bg-slate-200'}`} />
            ))}
          </div>
          <span className="text-sm font-medium text-slate-500">Question {questionNumber} of {maxQuestions}</span>
        </div>

        <Card className="text-center py-16 space-y-8">
          <div className={`w-24 h-24 rounded-full flex items-center justify-center mx-auto transition-colors ${isRecording ? 'bg-red-100 animate-pulse' : 'bg-brand-100'}`}>
            <Mic className={isRecording ? 'text-red-600' : 'text-brand-600'} size={40} />
          </div>
          
          <div className="space-y-2">
            <p className="text-slate-500 font-medium tracking-wide uppercase text-sm">Interviewer</p>
            <h3 className="text-2xl font-semibold text-slate-900">
              {currentQuestion || "Loading..."}
            </h3>
          </div>
        </Card>

        <div className="flex justify-center gap-4">
          <Button 
            variant={isRecording ? "danger" : "primary"} 
            className="rounded-full w-24 h-24 p-0 flex items-center justify-center"
            onClick={isRecording ? stopRecording : startRecording}
            disabled={isLoading}
          >
            {isLoading ? <LoadingSpinner className={isRecording ? 'text-white' : 'text-brand-600'} /> : (isRecording ? <Square fill="currentColor" size={32} /> : <Mic size={32} />)}
          </Button>
        </div>

      </div>
    </div>
  );
};
