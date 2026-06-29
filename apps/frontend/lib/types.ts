export type Theme = "neutral" | "info" | "success" | "warning" | "danger";

export interface Scene {
  id: string;
  title: string;
  subtitle: string | null;
  icon: string | null;
  theme: Theme;
  animation: "none" | "pulse" | "scroll";
  priority: number;
  enabled: boolean;
}

export interface DisplayState {
  active_scene: Scene | null;
  connected: boolean;
  driver: string;
  width: number;
  height: number;
}
