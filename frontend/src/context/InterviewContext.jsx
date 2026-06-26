import React, { createContext, useContext, useState } from 'react';

const InterviewContext = createContext(null);

export const InterviewProvider = ({ children }) => {
  const [sessionId, setSessionId] = useState(null);
  const [candidateName, setCandidateName] = useState('');
  const [role, setRole] = useState('');
  const [resumeText, setResumeText] = useState(null);
  
  const [currentQuestion, setCurrentQuestion] = useState('');
  const [questionNumber, setQuestionNumber] = useState(0);
  const [maxQuestions, setMaxQuestions] = useState(5);
  
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [reportMarkdown, setReportMarkdown] = useState('');

  // Audio elements
  const playAudio = (base64Audio) => {
    if (!base64Audio) return;
    const audio = new Audio("data:audio/mp3;base64," + base64Audio);
    audio.play();
  };

  return (
    <InterviewContext.Provider value={{
      sessionId, setSessionId,
      candidateName, setCandidateName,
      role, setRole,
      resumeText, setResumeText,
      currentQuestion, setCurrentQuestion,
      questionNumber, setQuestionNumber,
      maxQuestions, setMaxQuestions,
      isLoading, setIsLoading,
      error, setError,
      reportMarkdown, setReportMarkdown,
      playAudio
    }}>
      {children}
    </InterviewContext.Provider>
  );
};

export const useInterview = () => useContext(InterviewContext);
