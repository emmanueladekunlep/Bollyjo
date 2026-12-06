import fs from 'fs';
import { initializeApp } from 'firebase/app';
import { getFirestore, collection, getDocs } from 'firebase/firestore';

const envText = fs.readFileSync("C:\\Users\\Peace\\Desktop\\BollyJo-JockyBee-FULL\\.env", "utf-8");
const env = {};
for (const line of envText.split("\n")) {
  const parts = line.split("=");
  if (parts.length >= 2) env[parts[0].trim()] = parts.slice(1).join("=").trim();
}
const app = initializeApp({
  apiKey: env.VITE_FIREBASE_API_KEY,
  authDomain: env.VITE_FIREBASE_AUTH_DOMAIN,
  projectId: env.VITE_FIREBASE_PROJECT_ID,
  storageBucket: env.VITE_FIREBASE_STORAGE_BUCKET,
  messagingSenderId: env.VITE_FIREBASE_MESSAGING_SENDER_ID,
  appId: env.VITE_FIREBASE_APP_ID,
});
const db = getFirestore(app);
for (const col of ["products", "categories", "staff", "sales", "audit"]) {
  try {
    const snap = await getDocs(collection(db, col));
    const real = snap.docs.filter(d => d.id !== "_init" && d.data().name !== "_init");
    console.log(col + ": " + real.length + " real docs (total in Firestore: " + snap.size + ")");
    real.slice(0, 3).forEach(d => console.log("  - " + d.id + " | " + JSON.stringify(d.data()).slice(0, 120)));
  } catch (e) {
    console.log(col + ": READ FAILED - " + e.message);
  }
}
console.log("Done. Read-only, nothing written.");
process.exit(0);