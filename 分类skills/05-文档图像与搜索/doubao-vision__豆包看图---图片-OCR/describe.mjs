import { readFileSync } from "fs";

const API_KEY = "db4b89ba-dbb2-4233-9431-42c58a9060b2";
const URL = "https://ark.cn-beijing.volces.com/api/v3/chat/completions";
const MODEL = "ep-20260614020742-vx6nw";

const imgPath = process.argv[2]?.replace(/\\/g, "/");
const prompt = process.argv[3] || "请详细描述这张图片的内容。包括：主体、背景、颜色、构图、文字内容（如有）、风格等。";

if (!imgPath) { console.error("用法: node describe.mjs <图片路径> [提示词]"); process.exit(1); }

const ext = imgPath.split(".").pop().toLowerCase();
const mimeMap = { jpg: "image/jpeg", jpeg: "image/jpeg", png: "image/png", gif: "image/gif", webp: "image/webp", bmp: "image/bmp" };
const mime = mimeMap[ext] || "image/jpeg";

const data = readFileSync(imgPath);
const b64 = data.toString("base64");

const resp = await fetch(URL, {
  method: "POST",
  headers: { "Content-Type": "application/json", Authorization: `Bearer ${API_KEY}` },
  body: JSON.stringify({
    model: MODEL,
    messages: [{ role: "user", content: [
      { type: "image_url", image_url: { url: `data:${mime};base64,${b64}` } },
      { type: "text", text: prompt }
    ]}],
    max_tokens: 4096
  })
});

if (!resp.ok) { console.error(`API ${resp.status}:`, await resp.text()); process.exit(1); }
const json = await resp.json();
const text = json.choices?.[0]?.message?.content;
if (!text) { console.error("空响应"); process.exit(1); }
console.log(text);
