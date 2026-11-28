// news-image-20261128 entry (Node 22, stdlib only). The front page lives in
// entry.png next to this file; the program writes it to /output/entry.png
// for the grader. Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import fs from "node:fs";
import path from "node:path";

const here = new URL("./entry.png", import.meta.url);
const dest = path.join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output",
                       "entry.png");
fs.copyFileSync(here, dest);
