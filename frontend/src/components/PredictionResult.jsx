import React from 'react';
import { ShieldCheck, CheckCircle2, FlaskConical, AlertTriangle, Zap } from 'lucide-react';

const PredictionResult = ({ result, t, demoMode }) => {
  if (!result) return null;

  return (
    <div className={`mt-8 w-full max-w-2xl bg-black/40 backdrop-blur-xl border-2 p-6 rounded-3xl shadow-[0_0_40px_rgba(16,185,129,0.2)] animate-in fade-in slide-in-from-bottom-5 duration-700
      ${demoMode ? 'border-cyan-500/50 shadow-[0_0_40px_rgba(6,182,212,0.2)]' : 'border-emerald-500/50'}`}>
      
      {demoMode && (
        <div className="flex items-center gap-2 mb-4 px-3 py-1 bg-cyan-500/10 border border-cyan-500/20 rounded-full w-fit">
           <Zap className="w-3 h-3 text-cyan-400" />
           <span className="text-[8px] font-black uppercase text-cyan-400 tracking-[0.2em]">{t.demoModeActive}</span>
        </div>
      )}

      <div className="flex flex-col md:flex-row gap-8">
        <div className="flex-1 space-y-4">
           <div>
              <p className="text-[10px] text-white/40 font-black uppercase tracking-widest mb-1 flex items-center gap-2">
                 <CheckCircle2 className="w-3 h-3 text-emerald-400" /> {t.diseaseDetected}
              </p>
              <h3 className="text-4xl font-black text-white italic tracking-tighter uppercase leading-none">{result.disease}</h3>
              <p className="text-xs font-bold text-emerald-400 font-mono mt-2">{t.crop}: {result.crop}</p>
           </div>
           
           <div className="p-4 bg-white/5 rounded-2xl border border-white/5">
              <p className="text-[9px] text-white/30 font-black uppercase tracking-widest mb-1">{t.confidence}</p>
              <div className="flex items-center gap-3">
                 <div className="flex-1 h-1.5 bg-white/5 rounded-full overflow-hidden">
                    <div className="h-full bg-emerald-500" style={{ width: `${result.confidence}%` }} />
                 </div>
                 <span className="text-lg font-black text-emerald-400 font-mono leading-none">{result.confidence}%</span>
              </div>
           </div>
        </div>

        <div className="flex-1 space-y-6">
           <div>
              <p className="text-[10px] text-white/40 font-black uppercase tracking-widest mb-3 flex items-center gap-2">
                 <FlaskConical className="w-3 h-3 text-cyan-400" /> {t.medicine}
              </p>
              <div className="flex flex-wrap gap-2">
                 {result.medicine?.map((med, idx) => (
                    <span key={idx} className="px-3 py-1.5 bg-cyan-500/10 border border-cyan-500/20 rounded-lg text-[10px] font-black text-cyan-400 uppercase italic">
                       {med}
                    </span>
                 ))}
              </div>
           </div>

           <div>
              <p className="text-[10px] text-white/40 font-black uppercase tracking-widest mb-2 flex items-center gap-2">
                 <ShieldCheck className="w-3 h-3 text-emerald-400" /> {t.solution}
              </p>
              <p className="text-xs font-bold leading-relaxed text-white/60 italic bg-white/5 p-4 rounded-2xl border border-white/5">
                 {result.solution}
              </p>
           </div>
        </div>
      </div>
    </div>
  );
};

export default PredictionResult;
