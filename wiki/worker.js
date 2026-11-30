import { pipeline, env } from "./transformers.min.js";
import { lexicalIndex, lexicalRank, fuseRanks } from "./ranking.js";

// All assets live beside this worker, including on a project Pages subpath.
env.allowLocalModels = true;
env.allowRemoteModels = false;
env.localModelPath = new URL("./", import.meta.url).href;
env.backends.onnx.wasm.wasmPaths = env.localModelPath;
env.backends.onnx.wasm.numThreads = 1;

let initialized;
async function initialize() {
  const response = await fetch(new URL("index.json", import.meta.url));
  if (!response.ok) throw new Error("Index unavailable");
  const index = await response.json();
  const bytes = Uint8Array.from(atob(index.vectors_f32le), c => c.charCodeAt(0));
  const vectors = new Float32Array(bytes.buffer);
  if (index.schema_version !== 1 || vectors.length !== index.dimensions * index.documents.length) {
    throw new Error("Index dimensions do not match");
  }
  if (index.fusion?.method !== "rrf" || !(index.fusion.rank_constant > 0)) {
    throw new Error("Missing RRF configuration");
  }
  const encoder = await pipeline("feature-extraction", index.revision, { quantized: true });
  return { index, vectors, encoder, lexical: lexicalIndex(index.documents) };
}

self.onmessage = async ({ data: question }) => {
  try {
    initialized ??= initialize();
    const { index, vectors, encoder, lexical } = await initialized;
    const encoded = await encoder(index.query_prefix + question.toLowerCase(), { pooling: "cls", normalize: true });
    const q = encoded.data;
    if (q.length !== index.dimensions) throw new Error("Model and index do not match");
    const ranked = index.documents.map((doc, row) => {
      let score = 0;
      const start = row * q.length;
      for (let i = 0; i < q.length; i++) score += q[i] * vectors[start + i];
      return { row, score };
    });
    ranked.sort((a, b) => b.score - a.score);
    const order = fuseRanks(ranked.map(hit => hit.row), lexicalRank(question, lexical), index.fusion.rank_constant);
    self.postMessage({ matches: order.slice(0, 5).map(row => index.documents[row]) });
  } catch (error) {
    console.error(error);
    self.postMessage({ error: true });
  }
};
