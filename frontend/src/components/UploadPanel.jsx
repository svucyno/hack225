import React from 'react';
import { Upload, Target, Loader2, Zap } from 'lucide-react';

const UploadPanel = ({ preview, loading, onFileChange, onPredict, t, imageSelected }) => {
  return (
    <div className="relative w-full max-w-2xl h-[60vh] flex items-center justify-center bg-black/20 rounded-[3rem] border border-emerald-500/10 shadow-inner group overflow-hidden">
      
      {/* Background decoration */}
      <div className="absolute inset-0 z-0 opacity-10 pointer-events-none hex-grid grayscale" />
      
      <div className="relative z-10 w-full h-full flex items-center justify-center p-12">
        {!preview ? (
          <div className="flex flex-col items-center gap-6 animate-pulse">
            <div className="w-40 h-40 rounded-full border-2 border-emerald-500/10 flex items-center justify-center bg-emerald-500/5 shadow-[0_0_40px_rgba(16,185,129,0.1)]">
               <Target className="w-20 h-20 text-emerald-500/20" />
            </div>
            <div className="text-center">
               <p className="text-sm font-black uppercase tracking-[0.3em] text-white/40">{t.waiting}</p>
               <p className="text-[9px] mt-2 text-white/20 uppercase font-black italic">{t.uploadImage}</p>
            </div>
          </div>
        ) : (
          <div className="relative group/leaf max-w-full max-h-full flex items-center justify-center">
            <img 
              src={preview} 
              alt="Holographic Specimen" 
              className={`max-w-[70%] max-h-[70%] object-contain rounded-3xl border-4 border-emerald-500/20 shadow-[0_0_60px_rgba(16,185,129,0.3)] 
              ${loading ? 'brightness-50 scale-95 saturate-[0.1]' : 'brightness-100 scale-100 saturate-100'} transition-all duration-700`}
            />
            {loading && (
              <div className="absolute inset-x-0 h-1 bg-cyan-400 shadow-[0_0_30px_#06b6d4] scan-line z-20 pointer-events-none opacity-60" />
            )}
          </div>
        )}

        {loading && (
          <div className="absolute inset-x-0 bottom-12 flex flex-col items-center gap-4 bg-black/60 backdrop-blur-3xl px-12 py-6 rounded-[2rem] border border-cyan-500/30 z-30 animate-in zoom-in-95 duration-300">
             <Loader2 className="w-10 h-10 text-cyan-400 animate-spin" />
             <p className="text-[12px] font-black uppercase tracking-[0.5em] text-cyan-400 italic">{t.scanning}</p>
          </div>
        )}
      </div>

      {/* FOOTER ACTIONS WRAPPER */}
      <div className="absolute bottom-[-100px] group-hover:bottom-10 transition-all duration-500 flex gap-4 z-40">
         <label className="cursor-pointer">
            <input type="file" accept="image/*" className="hidden" onChange={onFileChange} />
            <div className="bg-emerald-500/10 border-2 border-emerald-500/30 px-8 py-4 rounded-[2rem] flex items-center gap-4 hover:bg-emerald-500/20 transition-all">
               <Upload className="w-5 h-5 text-emerald-400" />
               <span className="text-xs font-black uppercase tracking-widest text-emerald-400">{t.selectSpecimen}</span>
            </div>
         </label>
      </div>
    </div>
  );
};

export default UploadPanel;
