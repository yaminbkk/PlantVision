import type { MetadataRoute } from "next";

// Lets the phone add PlantVision to the home screen and open it full screen.
export default function manifest(): MetadataRoute.Manifest {
  return {
    name: "PlantVision",
    short_name: "PlantVision",
    description: "ตรวจโรคใบกล้วยและใบพริกจากรูปถ่าย",
    lang: "th",
    start_url: "/",
    display: "standalone",
    background_color: "#f3f8f1",
    theme_color: "#f3f8f1",
    icons: [
      { src: "/icon-192.png", sizes: "192x192", type: "image/png" },
      { src: "/icon-512.png", sizes: "512x512", type: "image/png" },
    ],
  };
}
