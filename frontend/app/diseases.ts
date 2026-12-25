export type Disease = { crop: string; name: string; healthy: boolean };

// Keys must match the class names returned by POST /predict.
const DISEASES: Record<string, Disease> = {
  banana_cordana: { crop: "กล้วย", name: "โรคใบจุดคอร์ดานา", healthy: false },
  banana_healthy: { crop: "กล้วย", name: "ใบปกติ", healthy: true },
  banana_pestalotiopsis: { crop: "กล้วย", name: "โรคใบจุดเพสทาโลทิออปซิส", healthy: false },
  banana_sigatoka: { crop: "กล้วย", name: "โรคใบจุดซิกาโตกา", healthy: false },
  chili_healthy: { crop: "พริก", name: "ใบปกติ", healthy: true },
  chili_leaf_curl: { crop: "พริก", name: "อาการใบหงิก", healthy: false },
  chili_leaf_spot: { crop: "พริก", name: "อาการใบจุด", healthy: false },
  chili_yellowish: { crop: "พริก", name: "อาการใบเหลือง", healthy: false },
};

export function getDisease(key: string): Disease {
  return DISEASES[key] ?? { crop: "ไม่ทราบชนิด", name: key, healthy: false };
}
