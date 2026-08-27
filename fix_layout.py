import sys

path = "frontend/src/app/layout.tsx"
with open(path, "w", encoding="utf-8") as f:
    f.write('''import type { Metadata } from "next";
import { Fustat } from "next/font/google";
import "./globals.css";

const fustat = Fustat({
  variable: "--font-fustat",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "HealthAgent",
  description: "AI-Powered Medical Diagnostic Assistant",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={${fustat.variable} font-sans h-full antialiased}
    >
      <body className="min-h-full flex flex-col">{children}</body>
    </html>
  );
}
''')
print("Fixed layout.tsx")
