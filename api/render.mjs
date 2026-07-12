import { readFile, writeFile } from "node:fs/promises";
import { basename } from "node:path";

const [fixturePath, outputPath = "output.pdf"] = process.argv.slice(2);

if (!fixturePath) {
  throw new Error("Usage: node api/render.mjs <fixture.md> [output.pdf]");
}

const apiKey = process.env.MD2PDF_API_KEY;

if (!apiKey) {
  throw new Error("Set MD2PDF_API_KEY before running this example.");
}

const markdown = await readFile(fixturePath, "utf8");
const request = {
  filename: basename(outputPath, ".pdf"),
  markdown,
  templateId: process.env.MD2PDF_TEMPLATE_ID || "executive",
};

if (process.env.MD2PDF_CUSTOM_TEMPLATE_ID) {
  request.customTemplateId = process.env.MD2PDF_CUSTOM_TEMPLATE_ID;
}

const response = await fetch(
  "https://markdowntopdfconverter.com/api/v1/convert",
  {
    method: "POST",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  },
);

if (!response.ok) {
  throw new Error(
    `PDF generation failed (${response.status}): ${await response.text()}`,
  );
}

await writeFile(outputPath, Buffer.from(await response.arrayBuffer()));
console.log(`Wrote ${outputPath}`);
