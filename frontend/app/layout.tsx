import type { Metadata, Viewport } from "next";
import { Noto_Sans_Thai } from "next/font/google";
import "./globals.css";

const notoThai = Noto_Sans_Thai({
  variable: "--font-thai",
  subsets: ["thai", "latin"],
});

export const metadata: Metadata = {
  title: "PlantVision",
  description: "ตรวจโรคใบกล้วยและใบพริกจากรูปถ่าย",
};

export const viewport: Viewport = {
  themeColor: "#f3f8f1",
  viewportFit: "cover", // needed for env(safe-area-inset-*) on iPhone
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="th" className={notoThai.variable}>
      <body>{children}</body>
    </html>
  );
}
