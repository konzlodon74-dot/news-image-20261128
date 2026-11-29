import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

// Entry for news-image-20261128: copy the composed poster to the output dir.
const src = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
