"use client";

import { useState, type ChangeEvent } from "react";
import { CameraIcon, ImageIcon, LeafIcon } from "./icons";
import styles from "./page.module.css";
import ResultPanel, { type Prediction } from "./ResultPanel";

const BAD_IMAGE = "เปิดไฟล์นี้เป็นรูปไม่ได้ ลองเลือกรูป JPG หรือ PNG";

export default function Home() {
  const [file, setFile] = useState<File | null>(null);
  const [preview, setPreview] = useState("");
  const [result, setResult] = useState<Prediction | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  function handleSelect(event: ChangeEvent<HTMLInputElement>) {
    const selected = event.target.files?.[0];
    event.target.value = ""; // lets the user pick the same file again
    if (!selected) return; // picker was cancelled: keep the current photo
    if (preview) URL.revokeObjectURL(preview);
    setFile(selected);
    setPreview(URL.createObjectURL(selected));
    setResult(null);
    setError("");
  }

  // The browser cannot show this file, so it is not a usable photo.
  function handleBadImage() {
    setFile(null);
    setPreview("");
    setError(BAD_IMAGE);
  }

  async function handlePredict() {
    if (!file) return;
    setError("");
    setLoading(true);
    const form = new FormData();
    form.append("file", file);
    try {
      const response = await fetch("/api/predict", { method: "POST", body: form });
      if (response.ok) setResult(await response.json());
      else if (response.status === 400) setError(BAD_IMAGE);
      else setError("ระบบวิเคราะห์ไม่ตอบสนอง รอสักครู่แล้วกดวิเคราะห์อีกครั้ง");
    } catch {
      setError("เชื่อมต่อไม่ได้ ตรวจอินเทอร์เน็ตแล้วกดวิเคราะห์อีกครั้ง");
    } finally {
      setLoading(false);
    }
  }

  // A photo that still needs analyzing makes "analyze" the main action.
  const ready = file !== null && result === null;

  return (
    <main className={styles.app}>
      <header className={styles.header}>
        <LeafIcon size={28} />
        <h1>PlantVision</h1>
      </header>

      <div className={result ? styles.stageSmall : styles.stage} aria-busy={loading}>
        {preview ? (
          // eslint-disable-next-line @next/next/no-img-element -- local blob URL
          <img src={preview} alt="รูปใบที่เลือก" onError={handleBadImage} />
        ) : (
          <div className={styles.empty}>
            <LeafIcon size={96} />
            <h2>ตรวจโรคใบกล้วยและใบพริก</h2>
            <p>
              ถ่ายทีละใบให้เต็มกรอบ
              <br />
              และเห็นชัดในที่สว่าง
            </p>
          </div>
        )}
        {loading && <div className={styles.scan} />}
      </div>

      <div className={styles.feedback} aria-live="polite">
        {loading && <p className={styles.hint}>กำลังวิเคราะห์รูป</p>}
        {error && <p className={styles.error}>{error}</p>}
        {result && <ResultPanel prediction={result} />}
      </div>

      <div className={styles.actions}>
        {ready && (
          <button className={styles.primary} onClick={handlePredict} disabled={loading}>
            {loading ? "กำลังวิเคราะห์" : "วิเคราะห์รูปนี้"}
          </button>
        )}
        <label className={ready ? styles.secondary : styles.primary}>
          <CameraIcon />
          {file ? "ถ่ายใหม่" : "ถ่ายรูป"}
          <input
            type="file"
            accept="image/*"
            capture="environment"
            onChange={handleSelect}
            disabled={loading}
          />
        </label>
        <label className={styles.secondary}>
          <ImageIcon />
          เลือกรูป
          <input
            type="file"
            accept="image/*"
            onChange={handleSelect}
            disabled={loading}
          />
        </label>
      </div>
    </main>
  );
}
