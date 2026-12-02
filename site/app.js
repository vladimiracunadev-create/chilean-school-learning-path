const $ = (selector) => document.querySelector(selector);
const state = { all: [], filtered: [], shown: 24 };
const controls = { query: $("#q"), level: $("#level"), subject: $("#subject"), coverage: $("#coverage") };
const freshDataRequest = Object.freeze({ cache: "no-store" });

function versionedDataUrl(path) {
  const url = new URL(path, document.baseURI);
  url.searchParams.set("v", document.documentElement.dataset.contentVersion);
  return url.toString();
}

function escapeHtml(value) {
  return String(value).replace(/[&<>'"]/g, (character) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "'": "&#39;", '"': "&quot;" })[character]);
}

function unique(key) {
  return [...new Set(state.all.map((item) => item[key]))].sort((a, b) => a.localeCompare(b, "es"));
}

function appendOptions(control, values) {
  control.insertAdjacentHTML("beforeend", values.map((value) => `<option value="${escapeHtml(value)}">${escapeHtml(value)}</option>`).join(""));
}

function normalize(value) {
  return value.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

function card(item) {
  const developed = item.editorial_status === "desarrollada";
  const integrated = item.editorial_status === "integrada";
  const draft = item.editorial_status === "borrador";
  const statusLabel = developed ? "Desarrollada" : integrated ? "Integrada" : draft ? "Borrador" : "Secuenciada";
  const statusClass = developed ? "developed" : integrated ? "integrated" : draft ? "draft" : "";
  return `<article class="card">
    <div class="card-top"><span class="tag">${escapeHtml(item.course)}</span><span class="card-status ${statusClass}">${statusLabel}</span><span class="card-index">${escapeHtml(item.class_code)}</span></div>
    <p class="meta">${escapeHtml(item.subject)} · ${escapeHtml(item.oa_code)}</p>
    <h3>${escapeHtml(item.topic)}</h3>
    <p class="axis">${escapeHtml(item.axis)}</p>
    <div class="card-footer"><p class="phase">${escapeHtml(item.phase)}<br>${item.lesson} de ${item.lesson_count}</p><a class="card-link" href="${escapeHtml(item.web_path)}" aria-label="Abrir ${escapeHtml(item.oa_code)}">Abrir →</a></div>
  </article>`;
}

function religionNotice() {
  const box = $("#religion-notice");
  const data = $("#religion-guides");
  if (!box || !data) return;
  const guides = JSON.parse(data.textContent);
  const level = controls.level.value;
  const subject = controls.subject.value;
  const religionSubject = guides.some((g) => g.subject === subject);
  const wanted = guides.filter((g) => (!level || g.course === level) && (!subject || g.subject === subject));
  if (!(level.startsWith("Religión (optativa)") || religionSubject) || !wanted.length) { box.hidden = true; box.innerHTML = ""; return; }
  box.innerHTML = `<p><strong>Religión (optativa).</strong> Cada religión se recorre una clase por vez, de la clase 1 en adelante. <a href="docs/religion/index.html">Ver todas las religiones</a>.</p><ul>${wanted.map((g) => `<li><strong>${escapeHtml(g.name)} · ${escapeHtml(g.level)}</strong> <a class="button primary" href="${escapeHtml(g.start)}">Empezar por la clase 1</a> <a href="${escapeHtml(g.guide)}">Guía del nivel</a></li>`).join("")}</ul>`;
  box.hidden = false;
}

function updateUrl() {
  const params = new URLSearchParams();
  if (controls.query.value.trim()) params.set("q", controls.query.value.trim());
  if (controls.level.value) params.set("nivel", controls.level.value);
  if (controls.subject.value) params.set("asignatura", controls.subject.value);
  if (controls.coverage.value) params.set("cobertura", controls.coverage.value);
  history.replaceState(null, "", `${location.pathname}${params.size ? `?${params}` : ""}${location.hash}`);
}

function render(reset = true) {
  if (reset) state.shown = 24;
  const term = normalize(controls.query.value.trim());
  state.filtered = state.all.filter((item) => {
    const haystack = normalize(`${item.topic} ${item.oa_code} ${item.oa_text} ${item.axis} ${item.subject}`);
    return (!term || haystack.includes(term)) && (!controls.level.value || item.course === controls.level.value) && (!controls.subject.value || item.subject === controls.subject.value) && (!controls.coverage.value || item.coverage === controls.coverage.value);
  });
  const visible = state.filtered.slice(0, state.shown);
  $("#result").textContent = `${state.filtered.length.toLocaleString("es-CL")} ${state.filtered.length === 1 ? "propuesta encontrada" : "propuestas encontradas"}`;
  $("#cards").innerHTML = visible.length ? visible.map(card).join("") : '<div class="empty-state"><h3>Sin coincidencias</h3><p>Prueba una palabra más amplia o limpia los filtros.</p></div>';
  $("#load-more").hidden = visible.length >= state.filtered.length;
  religionNotice();
  updateUrl();
}

function restoreFilters() {
  const params = new URLSearchParams(location.search);
  controls.query.value = params.get("q") || "";
  controls.level.value = params.get("nivel") || "";
  controls.subject.value = params.get("asignatura") || "";
  controls.coverage.value = params.get("cobertura") || "";
}

function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  localStorage.setItem("trayectoria-theme", theme);
  $("#theme-toggle").setAttribute("aria-label", theme === "dark" ? "Activar tema claro" : "Activar tema oscuro");
}

function updateCard(update, index) {
  const date = new Intl.DateTimeFormat("es-CL", { dateStyle: "long", timeZone: "UTC" }).format(new Date(`${update.date}T12:00:00Z`));
  const summary = update.summary.slice(0, 3).map((item) => `<li>${escapeHtml(item)}</li>`).join("");
  return `<article class="update-card${index === 0 ? " latest" : ""}"><div><span>${index === 0 ? "Última actualización" : "Actualización"}</span><time datetime="${escapeHtml(update.date)}">${escapeHtml(date)}</time></div><h3>${escapeHtml(update.title)}</h3><ul>${summary}</ul></article>`;
}

setTheme(localStorage.getItem("trayectoria-theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
$("#theme-toggle").addEventListener("click", () => setTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark"));
Object.values(controls).forEach((control) => control.addEventListener("input", () => render(true)));
$("#clear-filters").addEventListener("click", () => { Object.values(controls).forEach((control) => { control.value = ""; }); render(true); controls.query.focus(); });
$("#load-more").addEventListener("click", () => { state.shown += 24; render(false); });

fetch(versionedDataUrl("catalog.json"), freshDataRequest)
  .then((response) => { if (!response.ok) throw new Error(`HTTP ${response.status}`); return response.json(); })
  .then((catalog) => {
    state.all = catalog.classes;
    $("#stats").innerHTML = [
      [catalog.course_count, "niveles"], [catalog.objective_count, "OA inventariados"], [catalog.class_count, "propuestas"], [catalog.editorial_counts.desarrollada, "clases desarrolladas"], [catalog.editorial_counts.integrada, "experiencias integradas"]
    ].map(([value, label]) => `<div class="stat"><strong>${value.toLocaleString("es-CL")}</strong><span>${label}</span></div>`).join("");
    appendOptions(controls.level, unique("course"));
    appendOptions(controls.subject, unique("subject"));
    appendOptions(controls.coverage, unique("coverage"));
    restoreFilters();
    render(true);
  })
  .catch(() => {
    $("#result").textContent = "No pudimos cargar el catálogo.";
    $("#cards").innerHTML = '<div class="empty-state"><h3>Catálogo no disponible</h3><p>Revisa tu conexión y vuelve a cargar la página.</p><button class="button dark-text" type="button" onclick="location.reload()">Reintentar</button></div>';
  });

fetch(versionedDataUrl("updates.json"), freshDataRequest)
  .then((response) => { if (!response.ok) throw new Error(`HTTP ${response.status}`); return response.json(); })
  .then((payload) => { $("#recent-updates").innerHTML = payload.updates.map(updateCard).join(""); })
  .catch(() => { $("#recent-updates").innerHTML = '<p class="updates-loading">No fue posible cargar el resumen. <a href="docs/changelog.html">Abre el historial completo</a>.</p>'; });
