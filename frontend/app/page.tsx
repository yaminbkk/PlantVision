"use client";

import { useState } from "react";
import styles from "./page.module.css"

type Result = {class: string; confidence: number}
const LABELS: Record<string, string> = {
  banana_cordana: "กล้วย: โรคใบจุดคอร์ดานา",
  banana_healthy: "กล้วย: ใบปกติ",
  banana_pestalotiopsis: "กล้วย: โรคใบจุดเพสทาโลทิออปซิส",
  banana_sigatoka: "กล้วย: โรคใบจุดซิกาโตกา",
  chili_healthy: "พริก: ใบปกติ",
  chili_leaf_curl: "พริก: อาการใบหงิก",
  chili_leaf_spot: "พริก: อาการใบจุด",
  chili_yellowish: "พริก: อาการใบเหลือง",
};

export default function Home() {
  const [file ,setFile] = useState<File | null>(null);

  const [result, setResult] = useState<Result | null>(null);
  const [error,setError] = useState("");
  const [preview, setPreview] = useState("");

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
    <main className={styles.main}>
      <h1 className={styles.title}>🌿 PlantVision</h1>
      <p>ตรวจโรคใบกล้วยและใบพริกจากรูปถ่าย</p>
      <input
        type="file"
        accept="image/*"
        onChange={(event) => {
        const selected = event.target.files?.[0] ?? null;
        setFile(selected);
        if (preview) URL.revokeObjectURL(preview);
        setPreview(selected ? URL.createObjectURL(selected) : "");
        setResult(null);
        setError("");}}/>
        {file && <p>{file.name}</p>}
        {preview && <img src={preview} alt="Selected leaf" width={300}/>}
        {file && <button onClick={handlePredict}>Predict</button>}
        {result && <p>{LABELS[result.class] ?? result.class}:{(result.confidence * 100).toFixed(1)}%</p>}
        {error && <p>{error}</p>}
    </main>
  )
}
