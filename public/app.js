const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];
const money = (v, d = 1) => `£${Number(v || 0).toFixed(d)}m`;
const clamp = (n, a, b) => Math.max(a, Math.min(b, n));
const esc = (value) => String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[char]));
const shortDate = (value) => new Intl.DateTimeFormat("en-GB", { day: "2-digit", month: "short", year: "numeric" }).format(new Date(value));

const state = {
  config: null,
  assets: [],
  filtered: [],
  selectedAsset: null,
  request: null,
  result: null,
  timelineIndex: 0,
  saved: JSON.parse(localStorage.getItem("sww-scenarios-v08") || "[]"),
  leaderboard: [],
  leaderboardChallenge: "drought-2030",
};

const weightDefinitions = [
  ["service", "Reliable service"], ["customer", "Customer value"], ["environment", "Environment"],
  ["finance", "Financial resilience"], ["compliance", "Requirements"],
];
const policyDefinitions = [
  ["annual_capex_budget_m", "Annual CAPEX budget", "£m", 0, 500, 1],
  ["annual_maintenance_budget_m", "Maintenance budget", "£m", 0, 250, 1],
  ["compliance_budget_m", "Compliance & assurance", "£m", 0, 100, 1],
  ["resilience_budget_pct", "CAPEX reserved for resilience", "%", 0, 50, 1],
  ["inspection_coverage_pct", "Annual inspection coverage", "%", 0, 100, 1],
  ["leakage_reduction_pct_pa", "Leakage reduction ambition", "% p.a.", 0, 10, 0.1],
  ["demand_management_pct", "Demand management", "%", 0, 30, 0.5],
  ["environmental_priority_pct", "Environmental allocation priority", "%", 0, 100, 1],
  ["tariff_change_pct_pa", "Real tariff change", "% p.a.", -10, 20, 0.25],
];

function defaultRequest() {
  return {
    name: "Strategy A", mode: "sandbox", challenge_id: null, start_year: 2026, horizon_years: 10,
    random_seed: 55001,
    policies: {
      annual_capex_budget_m: 85, annual_maintenance_budget_m: 34, compliance_budget_m: 12,
      resilience_budget_pct: 12, inspection_coverage_pct: 20, leakage_reduction_pct_pa: 1.2,
      demand_management_pct: 5, environmental_priority_pct: 35, tariff_change_pct_pa: 0,
      failure_response: "isolate_and_reroute",
    },
    value_weights: { service: 25, customer: 20, environment: 20, finance: 15, compliance: 20 },
    interventions: [], events: [],
  };
}

async function api(path, options = {}) {
  const response = await fetch(path, options);
  if (!response.ok) throw new Error((await response.text()).slice(0, 500));
  return response.json();
}

function toast(message, error = false) {
  const el = $("#toast");
  el.textContent = message;
  el.className = error ? "show error" : "show";
  setTimeout(() => { el.className = ""; }, 2800);
}

function show(view) {
  $$(".view").forEach((el) => el.classList.toggle("active", el.id === view));
  $$("#nav button").forEach((el) => el.classList.toggle("active", el.dataset.view === view));
  window.scrollTo({ top: 0, behavior: "smooth" });
  if (view === "portfolio") renderAssets();
  if (view === "plan") renderPlan();
  if (view === "results") renderResults();
  if (view === "compare") renderSaved();
  if (view === "leaderboard") loadLeaderboard();
}

function selectMode(mode, challenge = null) {
  state.request = defaultRequest();
  state.request.mode = mode;
  if (mode === "guided" && challenge) {
    state.request.challenge_id = challenge.id;
    state.request.name = challenge.name;
    state.request.horizon_years = challenge.horizon_years;
    Object.assign(state.request.policies, challenge.policy_defaults || {});
    $("#modeLabel").textContent = "Guided challenge";
    $("#modeBrief").textContent = challenge.brief;
  } else {
    $("#modeLabel").textContent = "Open sandbox";
    $("#modeBrief").textContent = "Configure a future, commit the plan and observe connected consequences.";
  }
  $("#scenarioName").value = state.request.name;
  renderPlan();
  show("plan");
}

function renderChallenges() {
  $("#challengeCards").innerHTML = state.config.challenges.map((challenge) => `
    <article class="challenge-card">
      <span class="tag guided">${challenge.difficulty || "Guided"} · ${challenge.horizon_years} rounds</span>
      <h3>${challenge.name}</h3><p>${challenge.brief}</p>
       <ul>${challenge.objectives.map((item) => `<li>${item.label}</li>`).join("")}</ul>
       <small class="challenge-rules">Budget and tariff caps keep public scores comparable.</small>
      <button class="primary choose-challenge" data-id="${challenge.id}">Play challenge</button>
    </article>`).join("");
  $$(".choose-challenge").forEach((button) => button.onclick = () => {
    selectMode("guided", state.config.challenges.find((item) => item.id === button.dataset.id));
  });
}

function estimatedRisk(asset) {
  return asset.failure_probability * asset.consequence_cost_m;
}

function riskClass(asset) {
  const risk = estimatedRisk(asset);
  return risk >= 2 ? "poor" : risk >= 0.5 ? "watch" : "good";
}

function renderAssets() {
  const term = $("#assetSearch").value.toLowerCase().trim();
  const system = $("#systemFilter").value;
  state.filtered = state.assets.filter((asset) => (!system || asset.system === system) && (!term || `${asset.name} ${asset.asset_type_label} ${asset.id}`.toLowerCase().includes(term)));
  const ranked = [...state.filtered].sort((a, b) => estimatedRisk(b) - estimatedRisk(a));
  $("#assetCount").textContent = `${ranked.length} of ${state.assets.length} assets`;
  $("#assetRows").innerHTML = ranked.map((asset) => `
    <tr data-id="${asset.id}"><td><b>${asset.name}</b><small>${asset.id} · ${asset.asset_type_label}</small></td>
    <td><span class="tag ${asset.system}">${asset.system}</span></td><td><span class="condition c${Math.ceil(asset.estimated_condition)}">${asset.estimated_condition.toFixed(1)}</span></td>
    <td>${Math.round(asset.uncertainty * 100)}%</td><td>${(asset.failure_probability * 100).toFixed(1)}%</td>
    <td>${money(estimatedRisk(asset), 2)}/y</td><td><button class="icon-button asset-open" aria-label="Open asset">→</button></td></tr>`).join("");
  $$("#assetRows tr").forEach((row) => row.onclick = () => selectAsset(row.dataset.id));
  renderMap(ranked);
  renderNetworkSummary();
}

function renderNetworkSummary() {
  const zones = state.config.zones || [];
  $("#networkSummary").innerHTML = zones.map((zone) => {
    const count = state.assets.filter((asset) => asset.zone_id === zone.id).length;
    const dependencies = state.assets.filter((asset) => asset.zone_id === zone.id && asset.dependency_ids?.length).length;
    return `<div><span>${esc(zone.name)}</span><b>${count} assets</b><small>${dependencies} connected dependencies</small></div>`;
  }).join("");
}

function renderMap(assets) {
  const minX = -0.08, maxX = 1.35, minY = 50.79, maxY = 51.42;
  $("#assetMap").innerHTML = `<div class="coast"></div>${assets.map((asset) => {
    const left = 5 + (asset.x - minX) / (maxX - minX) * 90;
    const top = 94 - (asset.y - minY) / (maxY - minY) * 88;
    return `<button class="map-asset ${riskClass(asset)}" data-id="${asset.id}" style="left:${left}%;top:${top}%" title="${asset.name}"></button>`;
  }).join("")}<span class="map-label north">N</span><span class="map-label kent">KENT</span><span class="map-label sussex">EAST SUSSEX</span>`;
  $$(".map-asset").forEach((point) => point.onclick = (event) => { event.stopPropagation(); selectAsset(point.dataset.id); });
}

function selectAsset(id) {
  const asset = state.assets.find((item) => item.id === id);
  if (!asset) return;
  state.selectedAsset = asset;
  $("#assetDetail").innerHTML = `
    <span class="tag simulated">simulated</span><p class="eyebrow">${asset.asset_type_label} · ${asset.id}</p><h2>${asset.name}</h2>
    <div class="network-path"><span>${esc(asset.zone_name)}</span><b>Network tier ${asset.network_tier}</b><small>${asset.dependency_ids?.length ? `Depends on ${asset.dependency_ids.join(", ")}` : "Upstream source asset"}</small></div>
    <div class="metric-grid"><div><span>Estimated condition</span><b>${asset.estimated_condition.toFixed(1)}/5</b></div>
    <div><span>Uncertainty</span><b>±${Math.round(asset.uncertainty * 100)}%</b></div><div><span>Failure probability</span><b>${(asset.failure_probability * 100).toFixed(1)}%</b></div>
    <div><span>Estimated annual risk</span><b>${money(estimatedRisk(asset), 2)}</b></div><div><span>Criticality</span><b>${asset.criticality}/5</b></div><div><span>Replacement</span><b>${money(asset.replacement_cost_m, 2)}</b></div></div>
    <div class="uncertainty-note"><b>True condition hidden</b><p>Inspection reduces uncertainty and reveals the synthetic true condition in the debrief.</p></div>
    <label>Action<select id="assetAction"><option value="inspect">Inspect</option><option value="maintain">Maintain</option><option value="refurbish" selected>Refurbish</option><option value="replace">Replace</option></select></label>
    <div class="mini-form"><label>Round<input id="assetYear" type="number" min="1" max="25" value="1"></label><label>Priority<input id="assetPriority" type="number" min="1" max="5" value="3"></label></div>
    <button class="primary wide" id="addIntervention">Add to programme</button>`;
  $("#addIntervention").onclick = () => addIntervention(asset.id, $("#assetAction").value, +$("#assetYear").value, +$("#assetPriority").value);
}

function addIntervention(assetId, action, year, priority) {
  state.request ||= defaultRequest();
  const existing = state.request.interventions.find((item) => item.asset_id === assetId && item.year === year);
  if (existing) Object.assign(existing, { action, priority });
  else state.request.interventions.push({ asset_id: assetId, action, year, priority });
  toast("Intervention added to the programme");
  renderPlan();
}

function renderPlan() {
  state.request ||= defaultRequest();
  $("#scenarioName").value = state.request.name;
  const guided = state.request.mode === "guided";
  const challenge = guided ? state.config.challenges.find((item) => item.id === state.request.challenge_id) : null;
  $("#objectivePanel").classList.toggle("hidden", !challenge);
  if (challenge) $("#objectivePanel").innerHTML = `<b>${challenge.name} objectives</b>${challenge.objectives.map((item) => `<span>◉ ${item.label}</span>`).join("")}<small>Fair-play limits: CAPEX ≤ £${challenge.rules.capex_max_m}m/y · maintenance ≤ £${challenge.rules.maintenance_max_m}m/y · tariff ≤ ${challenge.rules.tariff_max_pct}%/y · ${challenge.rules.intervention_max} planned actions.</small>`;

  $("#weightControls").innerHTML = weightDefinitions.map(([key, label]) => `<label>${label}<span><input class="weight-input" data-key="${key}" type="number" min="0" max="100" value="${state.request.value_weights[key]}"><i>%</i></span></label>`).join("");
  $$(".weight-input").forEach((input) => input.oninput = () => { state.request.value_weights[input.dataset.key] = +input.value; updateWeightTotal(); });
  updateWeightTotal();

  $("#policyControls").innerHTML = policyDefinitions.map(([key, label, unit, min, max, step]) => `<label>${label}<span><input class="policy-input" data-key="${key}" type="number" min="${min}" max="${max}" step="${step}" value="${state.request.policies[key]}"><i>${unit}</i></span></label>`).join("") + `
    <label>Failure response strategy<span><select id="failureResponse"><option value="emergency_repair">Emergency repair</option><option value="isolate_and_reroute">Isolate & reroute</option><option value="defer_noncritical">Defer non-critical repairs</option></select></span></label>
    <label>Simulation horizon<span><input id="horizonYears" type="number" min="1" max="25" value="${state.request.horizon_years}"><i>years</i></span></label>
    <label>Random seed<span><input id="randomSeed" type="number" min="0" value="${state.request.random_seed}"><i>repeatable</i></span></label>`;
  $$(".policy-input").forEach((input) => input.oninput = () => { state.request.policies[input.dataset.key] = +input.value; });
  $("#failureResponse").value = state.request.policies.failure_response;
  $("#failureResponse").onchange = () => { state.request.policies.failure_response = $("#failureResponse").value; };
  $("#horizonYears").oninput = () => { state.request.horizon_years = +$("#horizonYears").value; };
  $("#randomSeed").oninput = () => { state.request.random_seed = +$("#randomSeed").value; };
  renderEvents(); renderInterventions(); renderStatutory();
}

function updateWeightTotal() {
  const total = Object.values(state.request.value_weights).reduce((sum, value) => sum + Number(value), 0);
  $("#weightTotal").textContent = `${total}%`;
  $("#weightTotal").classList.toggle("warn", total !== 100);
}

function renderEvents() {
  if (!state.request.events.length) {
    $("#eventList").innerHTML = `<p class="empty-row">No facilitator-selected events. Random asset failures still occur.</p>`;
    return;
  }
  $("#eventList").innerHTML = state.request.events.map((event, index) => `<div class="event-row"><select data-field="event_type" data-i="${index}">${state.config.events.map((item) => `<option value="${item.id}" ${item.id === event.event_type ? "selected" : ""}>${item.name}</option>`).join("")}</select><label>Round<input data-field="year" data-i="${index}" type="number" min="1" max="25" value="${event.year}"></label><label>Severity<input data-field="severity" data-i="${index}" type="number" min="0.25" max="2" step="0.25" value="${event.severity}"></label><button class="remove-event" data-i="${index}">×</button></div>`).join("");
  $$("#eventList select,#eventList input").forEach((input) => input.onchange = () => { state.request.events[+input.dataset.i][input.dataset.field] = input.dataset.field === "event_type" ? input.value : +input.value; });
  $$(".remove-event").forEach((button) => button.onclick = () => { state.request.events.splice(+button.dataset.i, 1); renderEvents(); });
}

function renderInterventions() {
  $("#planCount").textContent = state.request.interventions.length;
  if (!state.request.interventions.length) { $("#interventionList").innerHTML = `<p class="empty-row">Add an asset from the World view.</p>`; return; }
  $("#interventionList").innerHTML = state.request.interventions.sort((a, b) => a.year - b.year).map((item, index) => {
    const asset = state.assets.find((a) => a.id === item.asset_id);
    return `<div class="plan-row"><span><b>${asset?.name || item.asset_id}</b><small>Round ${item.year} · priority ${item.priority}</small></span><select data-i="${index}"><option ${item.action === "inspect" ? "selected" : ""}>inspect</option><option ${item.action === "maintain" ? "selected" : ""}>maintain</option><option ${item.action === "refurbish" ? "selected" : ""}>refurbish</option><option ${item.action === "replace" ? "selected" : ""}>replace</option></select><button data-i="${index}">×</button></div>`;
  }).join("");
  $$("#interventionList select").forEach((el) => el.onchange = () => { state.request.interventions[+el.dataset.i].action = el.value; });
  $$("#interventionList button").forEach((el) => el.onclick = () => { state.request.interventions.splice(+el.dataset.i, 1); renderInterventions(); });
}

function renderStatutory() {
  const items = state.config.requirements.filter((item) => item.kind === "statutory");
  $("#statutoryList").innerHTML = items.map((item) => `<div class="guardrail"><b>${item.name}</b><small>${item.description}</small><span>Threshold proxy: ${item.metric.replaceAll("_", " ")} ≤ ${item.threshold}</span></div>`).join("");
}

async function runSimulation() {
  const total = Object.values(state.request.value_weights).reduce((sum, value) => sum + Number(value), 0);
  if (total <= 0) return toast("Value weights must total more than zero", true);
  state.request.name = $("#scenarioName").value.trim() || "Working scenario";
  const button = $("#runSimulation"); button.disabled = true; button.textContent = "Simulating…";
  try {
    state.result = await api("/api/simulate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(state.request) });
    state.timelineIndex = state.result.timeline.length - 1;
    toast("Scenario complete — debrief ready"); show("results");
  } catch (error) { toast(`Simulation failed: ${error.message}`, true); }
  finally { button.disabled = false; button.textContent = "Run scenario"; }
}

function renderResults() {
  $("#noResults").classList.toggle("hidden", !!state.result);
  $("#resultsBody").classList.toggle("hidden", !state.result);
  if (!state.result) return;
  const summary = state.result.summary;
  $("#resultTitle").textContent = state.result.scenario.name;
  const cards = [
    ...(state.result.competitive.eligible ? [["Leaderboard", state.result.competitive.score, "competitive"]] : []),
    ["Value", summary.final_value_score, "score"], ["Service", summary.final_service_score, "score"],
    ["Customer", summary.final_customer_score, "score"], ["Environment", summary.final_environment_score, "score"],
    ["Compliance", summary.final_compliance_score, "score"], ["Total CAPEX", money(summary.total_capex_m), "money"],
  ];
  $("#scoreCards").innerHTML = cards.map(([label, value, type]) => `<div class="score-card ${type}"><span>${label}</span><strong>${value}</strong><small>${type === "competitive" ? "out of 1,000" : type === "score" ? "out of 100" : "over horizon"}</small></div>`).join("");
  $("#publishScore").classList.toggle("hidden", !state.result.competitive.eligible);
  $("#timelineSlider").max = state.result.timeline.length - 1;
  $("#timelineSlider").value = state.timelineIndex;
  renderTimelineYear(); renderTrajectory(); renderDebrief(); renderLearningReview();
}

function renderTimelineYear() {
  const year = state.result.timeline[state.timelineIndex];
  $("#timelineYear").textContent = year.year;
  $("#timelineSlider").value = state.timelineIndex;
  const eventHtml = year.events.length ? year.events.map((event) => `<span class="event-chip">${event.replaceAll("_", " ")}</span>`).join("") : `<span class="quiet">No scripted shock</span>`;
  $("#yearDetail").innerHTML = `<div class="year-summary"><div><p class="eyebrow">Round ${year.step}</p><h2>${year.failures.length} failures · ${year.completed_interventions.length} completed · ${year.deferred_interventions.length} deferred</h2><div>${eventHtml}</div></div><div class="year-score"><span>Value</span><strong>${year.value_score}</strong></div></div>
    <div class="environment-strip"><div><span>${year.environment_state.headline}</span><b>${year.environment_state.rainfall_index}</b><small>rainfall index</small></div><div><span>Temperature anomaly</span><b>+${year.environment_state.temperature_anomaly_c}°C</b><small>synthetic climate state</small></div><div><span>Catchment level</span><b>${year.environment_state.catchment_level_pct}%</b><small>synthetic storage context</small></div><div><span>Connected impact</span><b>${year.metrics.customers_affected.toLocaleString("en-GB")}</b><small>customers affected</small></div></div>
    <div class="year-kpis"><div><span>CAPEX</span><b>${money(year.capex_m)}</b></div><div><span>OPEX</span><b>${money(year.opex_m)}</b></div><div><span>Interruptions</span><b>${year.metrics.interruptions_minutes} min</b></div><div><span>Water available</span><b>${year.metrics.water_availability_pct}%</b></div><div><span>Cascades</span><b>${year.metrics.cascade_failures}</b></div><div><span>Gearing</span><b>${year.metrics.gearing_pct}%</b></div></div>
    <div class="zone-impact-grid">${year.zone_impacts.map((zone) => `<div class="zone-impact"><b>${esc(zone.zone_name)}</b><span>Water ${zone.water_availability_pct}% · wastewater ${zone.wastewater_capacity_pct}%</span><small>${zone.failed_assets} failures · ${zone.customers_at_risk.toLocaleString("en-GB")} customers at risk</small></div>`).join("")}</div>
    <div class="round-columns"><div><h3>Operations log</h3>${[...year.completed_interventions.map((item) => `✓ ${item.action} · ${item.asset_name}`), ...year.deferred_interventions.map((item) => `↷ deferred ${item.action} · ${item.asset_name || item.asset_id}`)].map((line) => `<p>${line}</p>`).join("") || "<p>No planned intervention activity.</p>"}</div><div><h3>Failures and response</h3>${year.failures.slice(0, 8).map((item) => `<p><b>${item.cascade ? "↳ cascade · " : ""}${item.asset_name}</b><small>${item.zone_name} · ${item.response.replaceAll("_", " ")} · ${item.customers_affected.toLocaleString("en-GB")} customers</small></p>`).join("") || "<p>No stochastic failures this round.</p>"}</div></div>`;
  $("#requirementResults").innerHTML = year.requirements.map((item) => `<div class="requirement-row"><span><b>${item.name}</b><small>${item.kind} · ${item.adjustable ? "adjustable policy" : "non-adjustable proxy"}</small></span><strong class="${item.status}">${item.status}</strong><i>${item.value} / ${item.threshold}</i></div>`).join("");
}

function renderTrajectory() {
  const points = state.result.timeline.map((row) => row.value_score);
  const w = 640, h = 220, p = 28;
  const poly = points.map((v, i) => `${p + i * (w - p * 2) / Math.max(1, points.length - 1)},${h - p - v / 100 * (h - p * 2)}`).join(" ");
  $("#trajectory").innerHTML = `<svg viewBox="0 0 ${w} ${h}" class="trajectory"><line x1="${p}" y1="${h-p}" x2="${w-p}" y2="${h-p}"/><line x1="${p}" y1="${p}" x2="${p}" y2="${h-p}"/><polyline points="${poly}"/>${points.map((v, i) => `<circle cx="${p + i * (w - p * 2) / Math.max(1, points.length - 1)}" cy="${h - p - v / 100 * (h - p * 2)}" r="4"><title>${state.result.timeline[i].year}: ${v}</title></circle>`).join("")}</svg>`;
  $("#finalAssets").innerHTML = state.result.final_assets.slice(0, 8).map((asset) => `<div class="residual-row"><span><b>${asset.name}</b><small>Est. ${asset.estimated_condition} · true ${asset.true_condition}${asset.condition_revealed ? " · inspected" : " · revealed in debrief"}</small></span><strong>${money(asset.annual_risk_m, 2)}/y</strong></div>`).join("");
}

function renderDebrief() {
  const result = state.result;
  let html = result.objective_results.length ? `<div class="objective-results">${result.objective_results.map((item) => `<p class="${item.passed ? "pass" : "fail"}">${item.passed ? "✓" : "×"} ${item.label}<small>Actual: ${item.value}</small></p>`).join("")}</div>` : `<p>Open sandbox run: use comparison to test a changed policy or intervention portfolio against this baseline.</p>`;
  if (result.competitive.eligible) html += `<div class="verified-score"><span>Verified challenge score</span><strong>${result.competitive.score} / 1,000</strong><small>Objectives ${result.competitive.breakdown.objectives} · value ${result.competitive.breakdown.value} · resilience ${result.competitive.breakdown.resilience} · stewardship ${result.competitive.breakdown.stewardship}</small></div>`;
  html += `<h3>Decision prompts</h3><ul><li>Which spend prevented risk, and which only responded after failure?</li><li>Where did an upstream dependency amplify customer or environmental impact?</li><li>Did inspections materially change the intervention programme?</li><li>Which customer or environmental consequence was displaced by a financial choice?</li><li>Were statutory proxies protected, or treated like adjustable policy?</li></ul><p class="privacy-note">Player identity is not collected during simulation. Publishing a score is optional and uses a public alias only.</p>`;
  $("#debrief").innerHTML = html;
}

function renderLearningReview() {
  $("#learningReview").innerHTML = state.result.learning_review.map((item) => `<article><div class="learning-score" style="--score:${item.score}%"><strong>${item.score}</strong><span>${esc(item.label)}</span></div><p>${esc(item.evidence)}</p><small><b>Reflect:</b> ${esc(item.next_step)}</small></article>`).join("");
}

function saveScenario() {
  const entry = { request: structuredClone(state.request), summary: state.result.summary, savedAt: new Date().toISOString() };
  state.saved = [...state.saved.filter((item) => item.request.name !== entry.request.name), entry].slice(-4);
  localStorage.setItem("sww-scenarios-v08", JSON.stringify(state.saved));
  toast("Scenario saved locally for comparison");
}

function renderSaved() {
  if (!state.saved.length) {
    $("#savedScenarios").innerHTML = `<article class="mode-card"><h3>No saved scenarios</h3><p>Run and save alternatives. Data stays in this browser.</p></article>`;
    $("#comparisonResult").innerHTML = `<div class="empty-state"><b>Save at least two scenarios</b><p>Run a scenario, save it, adjust the plan and run again.</p></div>`;
    return;
  }
  $("#savedScenarios").innerHTML = state.saved.map((item, index) => `<article class="saved-card"><label><input type="checkbox" class="compare-check" data-i="${index}" ${state.saved.length <= 4 ? "checked" : ""}><span></span></label><div><p class="eyebrow">${item.request.mode}</p><h3>${item.request.name}</h3><p>Value ${item.summary.final_value_score} · failures ${item.summary.total_failures} · CAPEX ${money(item.summary.total_capex_m)}</p></div><button class="remove-saved" data-i="${index}">×</button></article>`).join("") + `<button class="primary compare-button" id="runComparison">Compare selected futures</button>`;
  $$(".remove-saved").forEach((button) => button.onclick = () => { state.saved.splice(+button.dataset.i, 1); localStorage.setItem("sww-scenarios-v08", JSON.stringify(state.saved)); renderSaved(); });
  $("#runComparison").onclick = runComparison;
}

async function runComparison() {
  const selected = $$(".compare-check:checked").map((input) => state.saved[+input.dataset.i].request);
  if (selected.length < 2) return toast("Select at least two scenarios", true);
  try {
    const result = await api("/api/compare", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ scenarios: selected }) });
    const columns = ["final_value_score", "final_service_score", "final_customer_score", "final_environment_score", "final_compliance_score", "total_failures", "total_capex_m", "final_gearing_pct"];
    $("#comparisonResult").innerHTML = `<div class="panel-title"><div><p class="eyebrow">Highest synthetic value score</p><h2>${result.winner}</h2></div><span class="tag calculated">comparison</span></div><p>${result.basis}</p><div class="comparison-table"><table><thead><tr><th>Metric</th>${result.items.map((item) => `<th>${item.name}</th>`).join("")}</tr></thead><tbody>${columns.map((key) => `<tr><td>${key.replaceAll("_", " ")}</td>${result.items.map((item) => `<td>${key.endsWith("_m") ? money(item[key]) : item[key]}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
  } catch (error) { toast(`Comparison failed: ${error.message}`, true); }
}

function exportCsv() {
  const rows = [["year", "value_score", "service_score", "customer_score", "environment_score", "compliance_score", "failures", "capex_m", "opex_m", "leakage_ml_day", "gearing_pct"]];
  state.result.timeline.forEach((row) => rows.push([row.year, row.value_score, row.metrics.service_score, row.metrics.customer_score, row.metrics.environment_score, row.compliance_score, row.failures.length, row.capex_m, row.opex_m, row.metrics.leakage_ml_day, row.metrics.gearing_pct]));
  const blob = new Blob([rows.map((row) => row.join(",")).join("\n")], { type: "text/csv" });
  const link = document.createElement("a"); link.href = URL.createObjectURL(blob); link.download = `${state.result.scenario.name.replace(/[^a-z0-9]+/gi, "-").toLowerCase()}-timeline.csv`; link.click(); URL.revokeObjectURL(link.href);
}

async function loadLeaderboard() {
  if (!state.config) return;
  const challengeId = $("#leaderboardChallenge").value || state.leaderboardChallenge;
  state.leaderboardChallenge = challengeId;
  try {
    const board = await api(`/api/leaderboard?challenge_id=${encodeURIComponent(challengeId)}&limit=50`);
    state.leaderboard = board.items;
    $("#leaderboardTitle").textContent = `${board.challenge_name} ranking`;
    $("#leaderboardScoring").textContent = board.scoring;
    $("#leaderboardMode").textContent = board.status.production_ready ? "public board live" : "demo storage";
    $("#leaderboardMode").className = `tag ${board.status.production_ready ? "calculated" : "warn"}`;
    $("#leaderboardRows").innerHTML = board.items.map((item) => `<tr class="${item.rank <= 3 ? `podium podium-${item.rank}` : ""}"><td><b>${item.rank <= 3 ? ["🥇", "🥈", "🥉"][item.rank - 1] : `#${item.rank}`}</b></td><td><b>${esc(item.display_name)}</b></td><td>${esc(item.organisation || "—")}</td><td><strong>${item.score}</strong></td><td>${item.breakdown.objectives}</td><td>${item.breakdown.value}</td><td>${item.breakdown.resilience}</td><td>${shortDate(item.completed_at)}</td></tr>`).join("");
    $("#leaderboardEmpty").classList.toggle("hidden", board.items.length > 0);
    if (challengeId === "drought-2030") {
      $("#homeLeaders").innerHTML = board.items.slice(0, 3).map((item) => `<div><b>#${item.rank} ${esc(item.display_name)}</b><strong>${item.score}</strong></div>`).join("") || `<span>No published scores yet — set the benchmark.</span>`;
    }
  } catch (error) {
    $("#leaderboardRows").innerHTML = "";
    $("#leaderboardEmpty").classList.remove("hidden");
    $("#leaderboardEmpty").innerHTML = `<b>Leaderboard unavailable</b><p>${esc(error.message)}</p>`;
  }
}

function openPublish() {
  if (!state.result?.competitive?.eligible) return toast("Complete a guided challenge before publishing", true);
  const challengeId = state.result.scenario.challenge_id;
  state.leaderboardChallenge = challengeId;
  $("#leaderboardChallenge").value = challengeId;
  $("#publishHeading").textContent = `${state.result.scenario.name} · ${state.result.competitive.score} points`;
  $("#publishPanel").classList.remove("hidden");
  show("leaderboard");
  $("#publishPanel").scrollIntoView({ behavior: "smooth", block: "start" });
}

async function submitScore() {
  if (!state.result?.competitive?.receipt) return toast("No verified score receipt is available", true);
  const button = $("#submitScore");
  button.disabled = true; button.textContent = "Publishing…";
  try {
    const response = await api("/api/leaderboard/submit", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        display_name: $("#playerAlias").value,
        organisation: $("#playerOrganisation").value,
        public_consent: $("#publicConsent").checked,
        receipt: state.result.competitive.receipt,
      }),
    });
    toast(`Published at rank #${response.entry.rank}`);
    $("#publishPanel").classList.add("hidden");
    await loadLeaderboard();
  } catch (error) { toast(`Could not publish: ${error.message}`, true); }
  finally { button.disabled = false; button.textContent = "Publish verified score"; }
}

async function boot() {
  try {
    [state.config, state.assets] = await Promise.all([api("/api/config"), api("/api/assets").then((data) => data.items)]);
    state.request = defaultRequest();
    $("#leaderboardChallenge").innerHTML = state.config.challenges.map((item) => `<option value="${item.id}">${esc(item.name)} · ${esc(item.difficulty || "Guided")}</option>`).join("");
    $("#leaderboardChallenge").value = state.leaderboardChallenge;
    renderChallenges(); renderAssets(); renderPlan(); renderSaved(); loadLeaderboard();
    $("#limitations").innerHTML = state.config.model_limitations.map((item) => `<li>${item}</li>`).join("");
  } catch (error) {
    document.querySelector("main").innerHTML = `<article class="empty-page"><h1>Application could not start</h1><p>${error.message}</p></article>`;
  }
}

$$('[data-view]').forEach((button) => button.onclick = () => show(button.dataset.view));
$("#guidedStart").onclick = $("#guidedCard").onclick = () => { const panel = $("#challengePanel"); panel.classList.remove("hidden"); panel.scrollIntoView({ behavior: "smooth", block: "start" }); };
$("#closeChallenges").onclick = () => $("#challengePanel").classList.add("hidden");
$("#sandboxStart").onclick = $("#sandboxCard").onclick = () => selectMode("sandbox");
$("#systemFilter").onchange = renderAssets; $("#assetSearch").oninput = renderAssets;
$("#addEvent").onclick = () => { state.request.events.push({ event_type: "drought", year: 2, severity: 1 }); renderEvents(); };
$("#runSimulation").onclick = runSimulation;
$("#timelineSlider").oninput = () => { state.timelineIndex = +$("#timelineSlider").value; renderTimelineYear(); };
$("#prevYear").onclick = () => { state.timelineIndex = clamp(state.timelineIndex - 1, 0, state.result.timeline.length - 1); renderTimelineYear(); };
$("#nextYear").onclick = () => { state.timelineIndex = clamp(state.timelineIndex + 1, 0, state.result.timeline.length - 1); renderTimelineYear(); };
$("#saveScenario").onclick = saveScenario; $("#exportCsv").onclick = exportCsv;
$("#publishScore").onclick = openPublish;
$("#closePublish").onclick = () => $("#publishPanel").classList.add("hidden");
$("#submitScore").onclick = submitScore;
$("#leaderboardChallenge").onchange = loadLeaderboard;
$("#refreshLeaderboard").onclick = loadLeaderboard;
$("#clearSaved").onclick = () => { state.saved = []; localStorage.removeItem("sww-scenarios-v08"); renderSaved(); };

boot();
