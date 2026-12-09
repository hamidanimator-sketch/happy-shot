import express from "express";
import fs from "node:fs/promises";
import path from "node:path";

const app = express();
const PORT = process.env.API_PORT || 3001;
const DATA_DIR = path.resolve(process.cwd(), "data");
const FILE = path.join(DATA_DIR, "inquiries.json");
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i;

app.use(express.json({ limit: "64kb" }));

app.get("/api/health", (_req, res) => {
  res.json({ ok: true });
});

app.post("/api/inquiries", async (req, res) => {
  const body = req.body || {};
  const kind = body.kind === "distributor" ? "distributor" : "contact";
  const name = String(body.name || "").trim();
  const email = String(body.email || "").trim();
  const message = String(body.message || "").trim();
  const company = String(body.company || "").trim();
  const market = String(body.market || "").trim();

  const missing = [];
  if (!name) missing.push("name");
  if (!EMAIL_RE.test(email)) missing.push("email");
  if (!message) missing.push("message");
  if (kind === "distributor") {
    if (!company) missing.push("company");
    if (!market) missing.push("market");
  }
  if (missing.length > 0) {
    return res.status(400).json({ error: "Invalid fields", fields: missing });
  }

  const entry = {
    id: Date.now().toString(36) + Math.random().toString(36).slice(2, 6),
    kind,
    name,
    email,
    company,
    market,
    message,
    created_at: new Date().toISOString(),
  };

  await fs.mkdir(DATA_DIR, { recursive: true });
  const existing = JSON.parse(await fs.readFile(FILE, "utf8").catch(() => "[]"));
  existing.push(entry);
  await fs.writeFile(FILE, JSON.stringify(existing, null, 2));

  return res.status(201).json({ ok: true, id: entry.id });
});

app.listen(PORT, "0.0.0.0", () => {
  console.log("Happy Shot API listening on " + PORT);
});
