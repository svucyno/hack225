import React from 'react';
import { CloudRain, AlertTriangle, Thermometer, Droplets, Wind, Sun } from 'lucide-react';

const WeatherPanel = ({ weather, t }) => {
  return (
    <div className="bg-black/40 backdrop-blur-xl border border-emerald-500/20 p-5 rounded-3xl shadow-[0_0_40px_rgba(16,185,129,0.05)] relative overflow-hidden group">
      <div className="absolute top-0 left-0 w-8 h-8 border-t-2 border-l-2 border-emerald-500/40 rounded-tl-3xl transition-all group-hover:scale-110" />
      <div className="absolute bottom-0 right-0 w-8 h-8 border-b-2 border-r-2 border-emerald-500/40 rounded-br-3xl transition-all group-hover:scale-110" />
      
      <div className="flex items-center gap-3 mb-5 border-b border-white/5 pb-3">
         <div className="bg-emerald-500/10 p-2 rounded-xl">
            <CloudRain className="w-4 h-4 text-emerald-400" />
         </div>
         <h3 className="text-[10px] font-black uppercase tracking-[0.3em] text-emerald-400/80">{t.weatherAnalysis}</h3>
      </div>

      <div className="space-y-4">
         <MetricLine label={t.temp} value={`${weather.temperature}°C`} color="text-orange-400" />
         <MetricLine label={t.humidity} value={`${weather.humidity}%`} color="text-cyan-400" />
         <MetricLine label={t.rainfall} value={`${weather.rainfall}mm`} color="text-blue-500" />
      </div>

      <div className="mt-8 p-4 bg-orange-500/5 border border-orange-500/20 rounded-2xl">
         <div className="flex items-center gap-2 mb-2">
            <AlertTriangle className="w-4 h-4 text-orange-500" />
            <span className="text-[10px] font-black uppercase text-orange-500 tracking-widest leading-none">{t.risk}: {weather.risk}</span>
         </div>
         <p className="text-[9px] text-white/30 font-bold uppercase leading-tight">{weather.advice}</p>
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

export default WeatherPanel;
