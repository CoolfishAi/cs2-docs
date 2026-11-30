const form = document.getElementById("semantic-form");
const query = document.getElementById("semantic-query");
const status = document.getElementById("semantic-status");
const results = document.getElementById("semantic-results");
const siteRoot = new URL("../../", import.meta.url);
let worker;

function finish(message) {
  status.textContent = message;
  form.querySelector("button").disabled = false;
}

function onFailure() {
  worker?.terminate();
  worker = undefined;
  finish("语义检索加载失败。请重试，或使用页首的关键词搜索。");
}

function showResults({ data }) {
  if (data.error) {
    onFailure();
    return;
  }
  for (const doc of data.matches) {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = new URL(doc.meta.path.replace(/\.md(?=#|$)/, "/"), siteRoot);
    link.textContent = doc.title;
    const excerpt = document.createElement("p");
    excerpt.textContent = doc.text;
    item.append(link, excerpt);
    results.appendChild(item);
  }
  finish(`找到 ${data.matches.length} 段相关原文，已综合语义和关键词匹配排序。`);
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!query.value.trim()) return;
  form.querySelector("button").disabled = true;
  results.replaceChildren();
  status.textContent = "正在加载模型并检索…";
  try {
    if (!worker) {
      worker = new Worker(new URL("worker.js", import.meta.url), { type: "module" });
      worker.onmessage = showResults;
      worker.onerror = onFailure;
    }
    worker.postMessage(query.value.trim());
  } catch {
    onFailure();
  }
});
