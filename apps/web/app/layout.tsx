import type { Metadata } from "next";
import "./globals.css";
export const metadata: Metadata = { title: "ApexGPS — Discover performance GPS tools", description: "Explore and compare GPS lap timers, performance meters and motorsport apps." };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en" suppressHydrationWarning><body>{children}</body></html>; }
