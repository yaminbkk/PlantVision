"use client";

import { useState } from "react";

type Result = {class: string; confidence: number}

export default function Home() {
  const [file ,setFile] = useState<File | null>(null);

  const [result, setResult] = useState<Result | null>(null);
  const [error,setError] = useState("");

  async function handlePredict(){
    if (!file) return;
    setError("");
    const form = new FormData();
    form.append("file", file)
    try {
      const response = await fetch("http://127.0.0.1:8000/predict", {method:"POST",body:form,})
      const data = await response.json();
      if (response.ok) setResult(data);
      else setError(data.detail);
    }
    catch{
      setError("Cannot connect to API")
    }
  }


  return (
    <main>
      <h1>PlantVision</h1>
      <input
        type="file"
        accept="image/*"
        onChange={(event) => {
        setFile(event.target.files?.[0] ?? null);
        setResult(null);
        setError("")}}/>
        {file && <p>{file.name}</p>}
        {file && <button onClick={handlePredict}>Predict</button>}
        {result && <p>{result.class}:{(result.confidence * 100).toFixed(1)}%</p>}
        {error && <p>{error}</p>}
    </main>
  )
}
