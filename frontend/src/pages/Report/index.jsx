import React from 'react';
import { Card } from '../../components/ui/Card';
import { useInterview } from '../../context/InterviewContext';
import { Link } from 'react-router-dom';
import { Button } from '../../components/ui/Button';

export const ReportViewer = () => {
  const { reportMarkdown } = useInterview();

  if (!reportMarkdown) {
    return (
      <div className="min-h-screen flex flex-col items-center justify-center pt-24 pb-12 px-4 max-w-5xl mx-auto space-y-4">
        <p>No report available.</p>
        <Link to="/"><Button>Go Home</Button></Link>
      </div>
    );
  }

  return (
    <div className="min-h-screen pt-24 pb-12 px-4 max-w-4xl mx-auto space-y-8">
      <div className="space-y-2">
        <h1 className="text-3xl font-bold text-slate-900">Professional Analytics Report</h1>
        <p className="text-slate-500">Your interview has concluded.</p>
      </div>
      
      <Card className="prose prose-slate max-w-none">
        <pre className="whitespace-pre-wrap font-sans text-slate-800 bg-transparent border-none p-0">{reportMarkdown}</pre>
      </Card>
      
      <div className="flex justify-center pt-8">
         <Link to="/"><Button variant="secondary">Start New Interview</Button></Link>
      </div>
    </div>
  );
};
