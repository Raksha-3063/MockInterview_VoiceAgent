import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Navbar } from './components/layout/Navbar';
import { LandingPage } from './pages/Landing';
import { SetupInterview } from './pages/Setup';
import { VoiceInterview } from './pages/Interview';
import { ReportViewer } from './pages/Report';
import { NotFound } from './pages/NotFound';
import { InterviewProvider } from './context/InterviewContext';

function App() {
  return (
    <InterviewProvider>
      <BrowserRouter>
        <div className="min-h-screen bg-slate-50 font-sans">
          <Navbar />
          <main>
            <Routes>
              <Route path="/" element={<LandingPage />} />
              <Route path="/setup" element={<SetupInterview />} />
              <Route path="/interview" element={<VoiceInterview />} />
              <Route path="/report" element={<ReportViewer />} />
              <Route path="*" element={<NotFound />} />
            </Routes>
          </main>
        </div>
      </BrowserRouter>
    </InterviewProvider>
  );
}

export default App;
