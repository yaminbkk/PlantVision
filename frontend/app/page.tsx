"use client";

import { useState } from "react";

export default function Home() {
  const [file ,setFile] = useState<File | null>(null);

  return (
    <main>
      <h1>PlantVision</h1>
      <input
        type="file"
        accept="image/*"
        onChange={(event) => setFile(event.target.files?.[0] ?? null)}/>
        {file && <p>{file.name}</p>}
    </main>
  )
}
