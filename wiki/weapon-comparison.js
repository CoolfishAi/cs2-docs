(() => {
  const container = document.getElementById("weapon-comparison");
  const weapons = Array.from(document.querySelectorAll("[data-compare-weapon]"));
  if (!container || weapons.length < 2) return;

  const source = weapons[0].closest("table");
  const stats = Array.from(source.querySelectorAll("th [data-compare-stat]"), (label) => ({
    name: label.textContent,
    column: label.closest("th").cellIndex,
  }));
  if (!stats.length) return;

  container.innerHTML = `
    <fieldset>
      <legend>武器数据对比</legend>
      <div class="weapon-choices">
        <label>第一把武器<select></select></label>
        <label>第二把武器<select></select></label>
      </div>
      <div aria-live="polite" aria-atomic="true">
        <table aria-label="所选武器数据对比">
          <thead><tr><th scope="col">指标</th><th scope="col"></th><th scope="col"></th></tr></thead>
          <tbody></tbody>
        </table>
      </div>
    </fieldset>`;
  const selectors = Array.from(container.querySelectorAll("select"));
  const headings = container.querySelector("thead tr").cells;
  const results = container.querySelector("tbody");

  function render() {
    const selected = selectors.map((select) => weapons[select.selectedIndex]);
    selected.forEach((weapon, index) => { headings[index + 1].textContent = weapon.textContent; });
    results.textContent = "";
    for (const stat of stats) {
      const row = results.insertRow();
      const label = document.createElement("th");
      label.scope = "row";
      label.textContent = stat.name;
      row.appendChild(label);
      for (const weapon of selected) {
        row.insertCell().textContent = weapon.closest("tr").cells[stat.column].textContent;
      }
    }
  }

  selectors.forEach((select, index) => {
    for (const weapon of weapons) select.add(new Option(weapon.textContent, weapon.id));
    select.selectedIndex = index;
    select.addEventListener("change", render);
  });
  render();
})();
