"use client";

import { motion } from "framer-motion";
import type { Scene, Theme } from "@/lib/types";

const palette: Record<Theme, { background: string; primary: string; secondary: string }> = {
  neutral: { background: "#080b10", primary: "#f4f7fb", secondary: "#7b8798" },
  info: { background: "#061727", primary: "#38bdf8", secondary: "#bae6fd" },
  success: { background: "#061c13", primary: "#4ade80", secondary: "#bbf7d0" },
  warning: { background: "#231704", primary: "#fbbf24", secondary: "#fef3c7" },
  danger: { background: "#25080c", primary: "#fb4b5d", secondary: "#fecdd3" },
};

export function MatrixPreview({ scene }: { scene: Scene | null }) {
  const colors = palette[scene?.theme ?? "neutral"];
  return (
    <div className="relative mx-auto aspect-[2/1] w-full max-w-[768px] overflow-hidden rounded-[22px] border border-white/10 bg-black p-[3.5%] shadow-2xl shadow-black/50">
      <div
        className="relative h-full overflow-hidden rounded-lg"
        style={{ backgroundColor: colors.background, backgroundImage: "radial-gradient(circle, rgba(255,255,255,.15) 0 1px, transparent 1px)", backgroundSize: "12px 12px" }}
      >
        <motion.div
          animate={scene?.animation === "pulse" ? { opacity: [1, .55, 1] } : { opacity: 1 }}
          transition={{ duration: 1.8, repeat: Infinity }}
          className="absolute inset-y-0 left-0 w-2.5"
          style={{ backgroundColor: colors.primary }}
        />
        <div className="flex h-full flex-col justify-center px-[10%] font-mono uppercase tracking-[.08em]">
          <div className="truncate text-[clamp(20px,5.2vw,54px)] font-black leading-none" style={{ color: colors.primary }}>
            {scene?.title ?? "READY"}
          </div>
          <div className="mt-[4%] truncate text-[clamp(10px,2.2vw,22px)] font-bold" style={{ color: colors.secondary }}>
            {scene?.subtitle ?? "KnockBlock online"}
          </div>
        </div>
      </div>
      <span className="absolute right-4 top-3 rounded-full bg-black/70 px-2 py-1 font-mono text-[10px] text-white/50">64 × 32</span>
    </div>
  );
}
