import React from 'react';
import { Mic2 } from 'lucide-react';

export const Navbar = () => {
  return (
    <nav className="w-full h-16 border-b border-slate-200 bg-white/80 backdrop-blur-md fixed top-0 z-50 flex items-center px-8">
      <div className="flex items-center gap-2 text-brand-600 font-bold text-xl">
        <Mic2 size={24} />
        <span>InterviewVoice AI</span>
      </div>
    </nav>
  );
};
