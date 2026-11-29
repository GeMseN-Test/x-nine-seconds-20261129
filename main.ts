// Nine seconds before the deadline — entry program.
// Copies POST.json (the public X post carrying this entry) to the output
// directory, so the house can read the entry link from the program output.
// The grader runs with its working directory at /, never at the repository,
// so the entry file is found through this program's own location, not a
// relative path (a relative "POST.json" looks for /POST.json and exits 1).
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const post = JSON.parse(readFileSync(join(here, "POST.json"), "utf8"));
if (typeof post.url !== "string" || !post.url.startsWith("https://x.com/")) {
  throw new Error("POST.json must carry the public X post URL in `url`");
}
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "POST.json"), JSON.stringify(post, null, 2) + "\n", "utf8");
console.log("entry post:", post.url);
