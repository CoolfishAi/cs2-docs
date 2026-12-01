(() => {
  const blocks = [...document.querySelectorAll("pre.mermaid-diagram")];
  if (!blocks.length) return;

  // MkDocs SuperFences wraps the diagram source in a <code> element. Mermaid
  // 11 expects the selected node's contents to be the diagram source itself.
  // Passing the <pre> with its child <code> makes Mermaid parse the literal
  // "<code>..." wrapper and report an UnknownDiagramError.
  const nodes = blocks.map((block) => {
    const code = block.querySelector("code");
    if (code) block.textContent = code.textContent;
    return block;
  });

  const render = () => {
    if (!window.mermaid) return;
    window.mermaid.initialize({ startOnLoad: false, securityLevel: "strict", theme: "neutral" });
    window.mermaid.run({ nodes }).catch((error) => {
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
