(() => {
  const blocks = document.querySelectorAll("pre.mermaid");
  if (!blocks.length) return;

  const render = () => {
    if (!window.mermaid) return;
    window.mermaid.initialize({ startOnLoad: false, securityLevel: "strict", theme: "neutral" });
    window.mermaid.run({ nodes: [...blocks] }).catch((error) => {
      console.warn("Mermaid rendering failed", error);
    });
  };

  if (window.mermaid) {
    render();
    return;
  }

  const script = document.createElement("script");
  script.src = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js";
  script.defer = true;
  script.onload = render;
  document.head.appendChild(script);
})();
