import React from 'react';
import { FlaskConical, Droplet, Sprout } from 'lucide-react';

const SoilPanel = ({ soil, t }) => {
  return (
    <div className="bg-black/40 backdrop-blur-xl border border-emerald-500/20 p-5 rounded-3xl shadow-[0_0_40px_rgba(16,185,129,0.05)] relative overflow-hidden group">
      <div className="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-emerald-500/40 rounded-tl-3xl transition-all group-hover:scale-110" />
      <div className="absolute bottom-0 right-0 w-8 h-8 border-b-2 border-r-2 border-emerald-500/40 rounded-br-3xl transition-all group-hover:scale-110" />
      
      <div className="flex items-center gap-3 mb-5 border-b border-white/5 pb-3">
         <div className="bg-emerald-500/10 p-2 rounded-xl">
            <FlaskConical className="w-4 h-4 text-emerald-400" />
         </div>
         <h3 className="text-[10px] font-black uppercase tracking-[0.3em] text-emerald-400/80">{t.soilPrediction}</h3>
      </div>

      <div className="space-y-4">
         <MetricLine label={t.ph} value={soil.ph} color="text-orange-400" />
         <MetricLine label={t.nutrients} value={`${soil.nutrients}%`} color="text-emerald-400" />
      </div>

      <div className="mt-8 pt-6 border-t border-white/5">
         <div className="flex items-center gap-2 mb-2">
            <Sprout className="w-3.5 h-3.5 text-emerald-500" />
            <p className="text-[8px] text-white/20 font-black uppercase tracking-widest">{t.recommendedCropOriginal}</p>
         </div>
         <div className="flex flex-col gap-1 bg-white/5 p-4 rounded-2xl border border-white/5">
            <span className="text-xl font-black text-emerald-400 italic tracking-tighter uppercase leading-none">{soil.crop}</span>
            <span className="text-[9px] font-bold text-white/40 uppercase tracking-widest leading-relaxed">{soil.recommendation}</span>
         </div>
      </div>
    </div>
  );
};

const MetricLine = ({ label, value, color = "text-white/60" }) => (
  <div className="flex justify-between items-center py-1">
     <span className="text-[9px] text-white/20 font-bold uppercase tracking-widest">{label}</span>
     <span className={`text-[12px] font-black font-mono ${color}`}>{value}</span>
  </div>
);

export default SoilPanel;
