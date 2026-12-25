import { getDisease } from "./diseases";
import { AlertIcon, CheckIcon } from "./icons";
import styles from "./page.module.css";

export type Prediction = {
  class: string;
  confidence: number;
  probabilities: Record<string, number>;
};

// Below this the model is guessing, so the user is asked to retake the photo.
const LOW_CONFIDENCE = 0.6;

const percent = (value: number) => `${(value * 100).toFixed(1)}%`;

export default function ResultPanel({ prediction }: { prediction: Prediction }) {
  const disease = getDisease(prediction.class);
  const topThree = Object.entries(prediction.probabilities)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 3);

  return (
    <section className={styles.result}>
      <div className={disease.healthy ? styles.healthy : styles.diseased}>
        {disease.healthy ? <CheckIcon /> : <AlertIcon />}
        <div>
          <p>ใบ{disease.crop}</p>
          <h2>{disease.name}</h2>
        </div>
      </div>

      {prediction.confidence < LOW_CONFIDENCE && (
        <p className={styles.notice}>
          ผลนี้ยังไม่แน่นอน ลองถ่ายใหม่ให้เห็นใบเดียวชัดๆ ในที่สว่าง
        </p>
      )}

      <h3>ความมั่นใจของโมเดล</h3>
      <ul className={styles.scores}>
        {topThree.map(([key, value]) => {
          const item = getDisease(key);
          return (
            <li key={key}>
              <span>
                {item.crop}: {item.name}
              </span>
              <span className={styles.percent}>{percent(value)}</span>
              <span className={styles.track} aria-hidden="true">
                <span style={{ transform: `scaleX(${value})` }} />
              </span>
            </li>
          );
        })}
      </ul>

      <p className={styles.hint}>
        เป็นผลประเมินเบื้องต้นจากรูป รู้จักเฉพาะใบกล้วยและใบพริก
      </p>
    </section>
  );
}
