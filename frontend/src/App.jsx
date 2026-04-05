import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Brain, ChevronDown, Activity, Target, Zap } from 'lucide-react';
import { BarChart, Bar, ResponsiveContainer, Cell, AreaChart, Area } from 'recharts';

import { translations } from './translations';
import UploadPanel from './components/UploadPanel';
import PredictionResult from './components/PredictionResult';
import WeatherPanel from './components/WeatherPanel';
import SoilPanel from './components/SoilPanel';

// --- INITIAL MOCK DATA ---
const VHI_DATA = [{ day: 'Mon', h: 80 }, { day: 'Tue', h: 75 }, { day: 'Wed', h: 70 }, { day: 'Thu', h: 68 }, { day: 'Fri', h: 72 }, { day: 'Sat', h: 76 }, { day: 'Sun', h: 82 }];

const MOCK_PREDICTION = {
  crop: "Tomato",
  disease: "Early Blight",
  confidence: 96,
  medicine: ["Mancozeb", "Chlorothalonil"],
  solution: "Remove infected leaves and apply fungicide weekly"
};

const INITIAL_WEATHER = { temperature: 29, humidity: 68, rainfall: 12, risk: "Medium", advice: "Elevated fungal propagation risk detected." };
const INITIAL_SOIL = { ph: 6.5, nutrients: 72, crop: "Rice", recommendation: "Maintain pH 6.5. Monitor moisture hourly." };

const App = () => {
  // --- STATE ---
  const [lang, setLang] = useState('EN');
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [demoMode, setDemoMode] = useState(false);
  const [currentTime, setCurrentTime] = useState(new Date());

  const t = translations[lang];

  useEffect(() => {
    const timer = setInterval(() => setCurrentTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  // --- HANDLERS ---
  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      setImage(file);
      setPreview(URL.createObjectURL(file));
      setResult(null);
      setDemoMode(false);
    }
  };

  const handlePredict = async () => {
    if (!image) return;
    setLoading(true);
    setDemoMode(false);

    // Artificial scan delay for UX
    await new Promise(r => setTimeout(r, 2500));

    const formData = new FormData();
    formData.append("file", image);

    try {
      const response = await axios.post("http://localhost:5000/predict", formData);
      setResult(response.data);
    } catch (err) {
      console.warn("Backend Error: Switching to Demo Mode");
      setResult(MOCK_PREDICTION);
      setDemoMode(true);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen w-full bg-[#020617] text-white font-['Outfit'] overflow-auto flex flex-col p-6 lg:p-10 select-none relative">
      
      {/* Background decoration */}
      <div className="fixed inset-0 z-0 bg-[url('https://images.unsplash.com/photo-1500382017468-9049fed747ef?q=80&w=2600&auto=format&fit=crop')] bg-cover bg-center opacity-10 saturate-0 blur-[30px]" />
      <div className="fixed inset-0 z-0 bg-gradient-to-b from-[#020617] via-emerald-950/5 to-[#020617]" />

      {/* HEADER SECTION */}
      <header className="relative z-10 flex flex-col md:flex-row justify-between items-center gap-6 mb-10 border-b border-emerald-500/10 pb-10">
        <div className="flex items-center gap-5">
          <div className="bg-emerald-500/10 p-3.5 rounded-2xl border border-emerald-500/30 shadow-[0_0_30px_rgba(16,185,129,0.1)]">
            <Brain className="w-10 h-10 text-emerald-400" />
          </div>
          <div>
            <h1 className="text-3xl font-black uppercase tracking-tighter leading-none">{t.title.split(' ')[0]} <span className="text-emerald-500">{t.title.split(' ').slice(1).join(' ')}</span></h1>
            <p className="text-[10px] tracking-[0.5em] opacity-30 uppercase font-black mt-2 italic">Neural Diagnostic Network v3.2</p>
          </div>
        </div>
        
        <div className="flex items-center gap-6">
           <div className="hidden lg:flex flex-col items-end">
              <div className="flex items-center gap-3 px-6 py-2.5 bg-emerald-500/10 border border-emerald-500/30 rounded-full text-emerald-400 text-[10px] font-black uppercase tracking-[0.2em] shadow-lg">
                 <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
                 {t.systemStatus}
              </div>
              <span className="text-[10px] font-mono opacity-20 mr-4 mt-2 uppercase">{currentTime.toLocaleTimeString()}</span>
           </div>
           
           <div className="relative group">
              <button className="bg-white/5 border border-white/10 px-6 py-3 rounded-2xl text-[10px] font-black tracking-widest flex items-center gap-3 hover:bg-emerald-500/10 transition-all">
                 {lang} <ChevronDown className="w-4 h-4 text-emerald-400" />
              </button>
              <div className="absolute top-full right-0 mt-2 bg-slate-900 border border-white/10 rounded-2xl overflow-hidden hidden group-hover:block z-50 shadow-2xl min-w-[120px]">
                 {['EN', 'HI', 'TE'].map(l => (
                    <button key={l} onClick={() => setLang(l)} className="px-6 py-3 text-[10px] font-black hover:bg-emerald-500/10 block w-full text-left transition-colors uppercase tracking-widest">{l}</button>
                 ))}
              </div>
           </div>
        </div>
      </header>

      {/* DASHBOARD GRID */}
      <main className="relative z-10 flex-1 grid grid-cols-1 lg:grid-cols-12 gap-8 items-start mb-10">
        
        {/* LEFT NAV: STATISTICS */}
        <div className="lg:col-span-3 space-y-6">
          <div className="bg-black/40 border border-white/5 p-6 rounded-3xl space-y-6">
             <div className="flex items-center gap-3 border-b border-white/5 pb-4">
                <Activity className="w-4 h-4 text-emerald-500" />
                <span className="text-[9px] font-black uppercase tracking-widest text-white/40">Vegetation Data</span>
             </div>
             
             <div className="h-44 w-full">
                <ResponsiveContainer width="100%" height="100%">
                   <AreaChart data={VHI_DATA}>
                      <Area type="monotone" dataKey="h" stroke="#10b981" fill="#10b981" fillOpacity={0.1} strokeWidth={2} />
                   </AreaChart>
                </ResponsiveContainer>
             </div>

             <div className="pt-4 border-t border-white/5 flex justify-between items-center px-2">
                <div className="flex flex-col">
                   <span className="text-[8px] text-white/20 uppercase font-black tracking-widest leading-none mb-1">Growth Stability</span>
                   <span className="text-xl font-black font-mono text-emerald-400">84.2%</span>
                </div>
                <div className="bg-emerald-500/10 px-3 py-1.5 rounded-lg border border-emerald-500/20 text-[8px] font-black text-emerald-400 uppercase tracking-widest">Growth Optimal</div>
             </div>
          </div>

          <div className="p-6 bg-slate-900/40 rounded-3xl border border-white/5 flex items-center gap-4">
             <div className="bg-cyan-500/10 p-2.5 rounded-xl border border-cyan-500/20">
                <Activity className="w-4 h-4 text-cyan-400" />
             </div>
             <div>
                <p className="text-[8px] font-black text-white/30 uppercase tracking-[0.3em] leading-none mb-1">Satellite Latency</p>
                <p className="text-sm font-mono font-black italic text-cyan-400 leading-none">14.0 MS</p>
             </div>
          </div>
        </div>

        {/* CENTER: SCANNER & RESULT */}
        <div className="lg:col-span-6 flex flex-col items-center">
          <UploadPanel 
            preview={preview} 
            loading={loading} 
            onFileChange={handleFileChange} 
            onPredict={handlePredict} 
            t={t} 
          />

          {image && !result && !loading && (
             <button 
                onClick={handlePredict}
                className="mt-8 bg-emerald-500 text-black px-12 py-5 rounded-[2.5rem] font-black uppercase tracking-widest flex items-center gap-4 hover:bg-emerald-400 hover:scale-105 active:scale-95 transition-all shadow-[0_0_30px_rgba(16,185,129,0.4)]"
             >
                <Zap className="w-6 h-6" /> {t.uploadImage}
             </button>
          )}

          <PredictionResult result={result} t={t} demoMode={demoMode} />
        </div>

        {/* RIGHT PANEL: SENSOR DATA */}
        <div className="lg:col-span-3 space-y-6">
          <WeatherPanel weather={INITIAL_WEATHER} t={t} />
          <SoilPanel soil={INITIAL_SOIL} t={t} />
        </div>

      </main>

      {/* FOOTER SYSTEM HUD */}
      <footer className="relative z-10 mt-auto pt-10 flex justify-between items-end opacity-20 pointer-events-none">
         <div className="flex flex-col gap-2">
            <span className="text-[8px] font-black tracking-[0.5em] uppercase leading-none">Encryption: AES-256-AGRO</span>
            <span className="text-[8px] font-black tracking-[0.5em] uppercase leading-none">Protocol: GRID-SYNC-V3</span>
         </div>
         <p className="text-[10px] font-black uppercase tracking-[1em] text-white/60">AI Monitor // Automated Diagnostic Terminal</p>
      </footer>

    </div>
  );
};

export default App;
