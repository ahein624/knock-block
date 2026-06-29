import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = { title: "KnockBlock", description: "Your spaces, in pixels." };

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
