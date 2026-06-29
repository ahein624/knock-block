"use client";

import { useEffect, useState } from "react";
import { Activity, Blocks, CalendarClock, ChevronRight, CircleDot, Layers3, Plus, Radio } from "lucide-react";
import { api } from "@/lib/api";
import type { DisplayState, Scene } from "@/lib/types";
import { MatrixPreview } from "./matrix-preview";

const fallback: Scene[] = [
  { id: "demo", title: "ON CALL", subtitle: "Back at 2 PM", icon: "phone", theme: "danger", animation: "pulse", priority: 10, enabled: true },
];

export function Dashboard() {
  const [scenes, setScenes] = useState<Scene[]>(fallback);
  const [display, setDisplay] = useState<DisplayState>({ active_scene: fallback[0], connected: false, driver: "emulator", width: 64, height: 32 });

  useEffect(() => {
    Promise.all([api.scenes(), api.display()]).then(([nextScenes, nextDisplay]) => {
      if (nextScenes.length) setScenes(nextScenes);
      setDisplay(nextDisplay.active_scene ? nextDisplay : { ...nextDisplay, active_scene: nextScenes[0] ?? fallback[0] });
    }).catch(() => undefined);
    const socket = new WebSocket(process.env.NEXT_PUBLIC_WS_URL ?? "ws://localhost:8000/api/ws");
    socket.onmessage = (message) => {
      const event = JSON.parse(message.data) as { type: string; data: DisplayState };
      if (event.type === "display.changed") setDisplay(event.data);
    };
    return () => socket.close();
  }, []);

  const show = async (scene: Scene) => {
    setDisplay((current) => ({ ...current, active_scene: scene }));
    if (scene.id !== "demo") setDisplay(await api.show(scene.id));
  };

  return (
    <div className="min-h-screen lg:grid lg:grid-cols-[250px_1fr]">
      <aside className="hidden border-r border-[var(--line)] bg-[#0c0f14]/90 p-5 lg:flex lg:flex-col">
        <div className="flex items-center gap-3 px-2 py-3 text-lg font-black tracking-tight"><span className="grid size-9 place-items-center rounded-xl bg-[var(--accent)] text-black">K</span> KnockBlock</div>
        <nav className="mt-8 space-y-1 text-sm">
          {[['Overview', Activity], ['Scenes', Layers3], ['Schedule', CalendarClock], ['Plugins', Blocks]].map(([label, Icon], index) => (
            <button key={label as string} className={`flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-left ${index === 0 ? 'bg-white/8 text-white' : 'text-[var(--muted)] hover:bg-white/5 hover:text-white'}`}><Icon size={17} />{label as string}</button>
          ))}
        </nav>
        <div className="mt-auto rounded-2xl border border-[var(--line)] bg-[var(--surface)] p-3 text-xs text-[var(--muted)]"><div className="mb-1 flex items-center gap-2 font-bold text-white"><CircleDot size={14} className="text-emerald-400"/> Local system</div>Phase 1 · v0.1.0</div>
      </aside>

      <main className="mx-auto w-full max-w-[1440px] p-4 md:p-8 lg:p-10">
        <header className="mb-8 flex items-center justify-between">
          <div><p className="mb-1 text-xs font-bold uppercase tracking-[.18em] text-[var(--accent)]">Control room</p><h1 className="text-3xl font-black tracking-tight md:text-4xl">Good afternoon.</h1></div>
          <button className="flex items-center gap-2 rounded-xl bg-white px-4 py-2.5 text-sm font-bold text-black hover:bg-white/90"><Plus size={17}/> New scene</button>
        </header>

        <section className="grid gap-5 xl:grid-cols-[minmax(0,1.8fr)_minmax(300px,.8fr)]">
          <div className="rounded-3xl border border-[var(--line)] bg-[var(--surface)] p-4 md:p-7">
            <div className="mb-5 flex items-center justify-between"><div><h2 className="font-bold">Live display</h2><p className="mt-1 text-sm text-[var(--muted)]">What’s currently showing on the matrix.</p></div><span className="flex items-center gap-2 rounded-full bg-emerald-400/10 px-3 py-1.5 text-xs font-bold text-emerald-300"><Radio size={13}/> {display.connected ? 'Connected' : 'Preview'}</span></div>
            <MatrixPreview scene={display.active_scene}/>
          </div>
          <div className="grid grid-cols-2 gap-4 xl:grid-cols-1">
            <Metric label="Renderer" value={display.driver} detail={`${display.width} × ${display.height} canvas`} />
            <Metric label="Scenes" value={String(scenes.length).padStart(2, '0')} detail="Available now" />
            <Metric label="Next change" value="2:00 PM" detail="Office hours" wide />
          </div>
        </section>

        <section className="mt-8">
          <div className="mb-4 flex items-end justify-between"><div><h2 className="text-xl font-bold">Scenes</h2><p className="mt-1 text-sm text-[var(--muted)]">Switch the display without leaving the dashboard.</p></div><button className="flex items-center gap-1 text-sm font-bold text-[var(--muted)] hover:text-white">View all <ChevronRight size={16}/></button></div>
          <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
            {scenes.map((scene) => <button key={scene.id} onClick={() => show(scene)} className="group rounded-2xl border border-[var(--line)] bg-[var(--surface)] p-4 text-left transition hover:-translate-y-0.5 hover:border-white/20 hover:bg-[var(--surface-raised)]"><div className="mb-4 h-24 overflow-hidden rounded-xl"><MatrixPreview scene={scene}/></div><div className="flex items-center justify-between"><div><div className="font-bold">{scene.title}</div><div className="mt-1 text-xs text-[var(--muted)]">{scene.subtitle || 'No subtitle'}</div></div><ChevronRight size={18} className="text-[var(--muted)] transition group-hover:translate-x-1"/></div></button>)}
          </div>
        </section>
      </main>
    </div>
  );
}

function Metric({ label, value, detail, wide = false }: { label: string; value: string; detail: string; wide?: boolean }) {
  return <div className={`${wide ? 'col-span-2 xl:col-span-1' : ''} rounded-3xl border border-[var(--line)] bg-[var(--surface)] p-5`}><p className="text-xs font-bold uppercase tracking-[.14em] text-[var(--muted)]">{label}</p><p className="mt-4 truncate text-2xl font-black capitalize">{value}</p><p className="mt-1 text-xs text-[var(--muted)]">{detail}</p></div>;
}
