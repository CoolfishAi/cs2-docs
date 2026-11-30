// Match scripts/retrieval.py: Unicode code-point bigrams and log TF-IDF.
function countBigrams(text) {
  const chars = Array.from(text.toLowerCase().replace(/[\p{White_Space}\u001c-\u001f]+/gu, ""));
  const counts = new Map();
  for (let i = 1; i < chars.length; i++) {
    const gram = chars[i - 1] + chars[i];
    counts.set(gram, (counts.get(gram) ?? 0) + 1);
  }
  return counts;
}

function unitVector(counts, idf) {
  let squaredNorm = 0;
  for (const [gram, count] of counts) {
    const weight = (1 + Math.log(count)) * (idf.get(gram) ?? 1);
    counts.set(gram, weight);
    squaredNorm += weight * weight;
  }
  const norm = Math.sqrt(squaredNorm) || 1;
  for (const [gram, weight] of counts) counts.set(gram, weight / norm);
  return counts;
}

export function lexicalIndex(documents) {
  const docs = documents.map(doc => countBigrams(doc.title + doc.text));
  const idf = new Map();
  for (const counts of docs) {
    for (const gram of counts.keys()) idf.set(gram, (idf.get(gram) ?? 0) + 1);
  }
  for (const [gram, freq] of idf) idf.set(gram, 1 + Math.log((docs.length + 1) / (freq + 1)));
  const postings = new Map();
  docs.forEach((counts, row) => {
    for (const [gram, weight] of unitVector(counts, idf)) {
      if (!postings.has(gram)) postings.set(gram, []);
      postings.get(gram).push([row, weight]);
    }
  });
  return { idf, postings };
}

export function lexicalRank(query, { idf, postings }) {
  const scores = new Map();
  for (const [gram, weight] of unitVector(countBigrams(query), idf)) {
    for (const [row, docWeight] of postings.get(gram) ?? []) {
      scores.set(row, (scores.get(row) ?? 0) + weight * docWeight);
    }
  }
  return [...scores.keys()].sort((a, b) => scores.get(b) - scores.get(a) || b - a);
}

export function fuseRanks(dense, lexical, constant) {
  const scores = new Float64Array(dense.length);
  dense.forEach((row, i) => { scores[row] = 1 / (constant + i + 1); });
  lexical.forEach((row, i) => { scores[row] += 1 / (constant + i + 1); });
  // Stable sort retains dense order when reciprocal rank scores are equal.
  return dense.slice().sort((a, b) => scores[b] - scores[a]);
}
