import React from 'react';
import { Button } from '../../components/ui/Button';
import { useNavigate } from 'react-router-dom';

export const LandingPage = () => {
  const navigate = useNavigate();
  return (
    <div className="min-h-screen flex flex-col items-center justify-center pt-16 px-4 bg-slate-50">
      <div className="max-w-3xl text-center space-y-6">
        <h1 className="text-5xl md:text-6xl font-extrabold text-slate-900 tracking-tight">
          Ace Your Next Interview with <span className="text-brand-600">AI</span>
        </h1>
        <p className="text-xl text-slate-600 max-w-2xl mx-auto">
          Experience hyper-realistic voice interviews tailored to your resume. Get instant, professional feedback and actionable learning roadmaps.
        </p>
        <div className="pt-8">
          <Button onClick={() => navigate('/setup')} className="text-lg px-8 py-4">
            Start Mock Interview
          </Button>
        </div>
      </div>
    </div>
  );
};
