import type { DisplayState, Scene } from "./types";

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, { ...init, cache: "no-store" });
  if (!response.ok) throw new Error(`KnockBlock API returned ${response.status}`);
  return response.json() as Promise<T>;
}

export const api = {
  scenes: () => request<Scene[]>("/api/scenes"),
  display: () => request<DisplayState>("/api/display"),
  show: (sceneId: string) => request<DisplayState>(`/api/display/show?scene_id=${sceneId}`, { method: "POST" }),
};
