// Nine seconds before the deadline — entry program.
// Copies POST.json (the public X post carrying this entry) to /output,
// so the house can read the entry link from the program output.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";

const post = JSON.parse(readFileSync("POST.json", "utf8"));
if (typeof post.url !== "string" || !post.url.startsWith("https://x.com/")) {
  throw new Error("POST.json must carry the public X post URL in `url`");
}
mkdirSync("/output", { recursive: true });
writeFileSync("/output/POST.json", JSON.stringify(post, null, 2) + "\n", "utf8");
console.log("entry post:", post.url);
