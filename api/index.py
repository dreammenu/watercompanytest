<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>South Weald Water | Asset Management Sandbox</title>

<link
  rel="stylesheet"
  href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
/>

<style>
:root {
  --navy:#102a43;
  --blue:#087eaa;
  --light:#eef5f9;
  --green:#16835b;
  --red:#dc3545;
  --amber:#e5a100;
}

* { box-sizing:border-box; }

body {
  margin:0;
  font-family:Arial,sans-serif;
  background:var(--light);
  color:var(--navy);
}

header {
  background:var(--navy);
  color:white;
  padding:22px;
}

header h1 { margin:0 0 8px; }

nav {
  background:#173b59;
  display:flex;
  flex-wrap:wrap;
  gap:8px;
  padding:12px;
}

button {
  cursor:pointer;
  border-radius:6px;
  padding:10px 14px;
  border:1px solid #aaa;
}

nav button {
  background:transparent;
  color:white;
  border-color:#7192a8;
}

nav button:hover,nav button.active {
  background:#087eaa;
}

button:focus-visible,input:focus-visible {
  outline:3px solid orange;
  outline-offset:2px;
}

main {
  max-width:1400px;
  margin:auto;
  padding:24px;
}

.cards {
  display:grid;
  grid-template-columns:repeat(auto-fit,minmax(180px,1fr));
  gap:16px;
}

.card,.panel {
  background:white;
  padding:20px;
  border-radius:10px;
  box-shadow:0 2px 8px #00000012;
}

.card h3 {
  font-size:14px;
  color:#557086;
}

.card strong { font-size:25px; }

.panel { margin-top:20px; }

#map {
  height:520px;
  width:100%;
  border-radius:8px;
}

.asset-layout {
  display:grid;
  grid-template-columns:minmax(0,2fr) minmax(260px,1fr);
  gap:20px;
}

@media(max-width:800px) {
  .asset-layout { grid-template-columns:1fr; }
  #map { height:380px; }
}

input,select {
  padding:10px;
  border:1px solid #bbb;
  border-radius:6px;
  max-width:100%;
}

input[type=number] { width:180px; }

.action {
  background:var(--blue);
  color:white;
  border:none;
}

.status {
  color:var(--green);
  font-weight:bold;
}

.muted { color:#64748b; }

table {
  width:100%;
  border-collapse:collapse;
  font-size:14px;
}

th,td {
  text-align:left;
  padding:10px;
  border-bottom:1px solid #ddd;
}

tr:hover { background:#f1f5f9; }

.table-wrap { overflow-x:auto; }

.risk-high { color:var(--red);font-weight:bold; }
.risk-medium { color:#a36a00;font-weight:bold; }
.risk-low { color:var(--green);font-weight:bold; }

.result {
  background:#eef8fc;
  padding:20px;
  margin-top:20px;
  border-radius:8px;
}

.error {
  background:#fff0f0;
  padding:12px;
  border-radius:6px;
  color:#9b2020;
}

footer {
  text-align:center;
  padding:20px;
  color:#64748b;
}

</style>
</head>

<body>

<header>
  <h1>South Weald Water</h1>
  <p>Virtual Water Company | Asset Management Sandbox</p>
  <small>Kent & Sussex | Simulated Infrastructure</small>
</header>

<nav id="navigation">
  <button data-page="overview">Overview</button>
  <button data-page="assets">Asset Explorer</button>
  <button data-page="investment">Investment Sandbox</button>
  <button data-page="finance">Finance</button>
  <button data-page="standards">IAM & ISO 55000</button>
</nav>

<main id="content" aria-live="polite"></main>

<footer>
  South Weald Water | Educational Simulation Environment
</footer>

<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

<script>
const content = document.getElementById("content");

let ASSETS = [];
let PORTFOLIO = {};
let map = null;
let markers = [];
let selectedAssetId = null;

const money = value =>
  new Intl.NumberFormat("en-GB",{
    style:"currency",
    currency:"GBP",
    maximumFractionDigits:0
  }).format(value || 0);

const number = value =>
  new Intl.NumberFormat("en-GB").format(value || 0);

function riskClass(score) {
  if(score >= 1.5) return "risk-high";
  if(score >= 0.6) return "risk-medium";
  return "risk-low";
}

function riskLabel(score) {
  if(score >= 1.5) return "High";
  if(score >= 0.6) return "Medium";
  return "Low";
}

function escapeHTML(value) {
  return String(value ?? "").replace(/[&<>"']/g,c=>({
    "&":"&amp;",
    "<":"&lt;",
    ">":"&gt;",
    '"':"&quot;",
    "'":"&#39;"
  })[c]);
}

async function api(endpoint) {
  const response = await fetch(endpoint);

  if(!response.ok) {
    throw new Error("API error: " + response.status);
  }

  return response.json();
}

async function loadData() {
  try {
    const [assets,portfolio] = await Promise.all([
      api("/api/assets"),
      api("/api/portfolio")
    ]);

    ASSETS = assets.assets || [];
    PORTFOLIO = portfolio;
    return true;
  } catch(error) {
    content.innerHTML =
      `<div class="error">
        Unable to load the asset management API.
        ${escapeHTML(error.message)}
      </div>`;
    return false;
  }
}

function setActive(page) {
  document.querySelectorAll("nav button").forEach(button=>{
    button.classList.toggle(
      "active",
      button.dataset.page === page
    );
  });
}

async function showPage(page) {
  setActive(page);

  if(map) {
    map.remove();
    map = null;
  }

  if(page === "overview") return showOverview();
  if(page === "assets") return showAssets();
  if(page === "investment") return showInvestment();
  if(page === "finance") return showFinance();
  if(page === "standards") return showStandards();
}

async function showOverview() {
  content.innerHTML = "<h2>Loading company overview...</h2>";

  if(!await loadData()) return;

  content.innerHTML = `
    <h2>Company Overview</h2>

    <div class="cards">
      <div class="card">
        <h3>Total Assets</h3>
        <strong>${number(PORTFOLIO.total_assets)}</strong>
      </div>

      <div class="card">
        <h3>Portfolio Replacement Value</h3>
        <strong>${money(PORTFOLIO.replacement_value)}</strong>
      </div>

      <div class="card">
        <h3>High-Risk Assets</h3>
        <strong class="risk-high">
          ${number(PORTFOLIO.high_risk_assets)}
        </strong>
      </div>

      <div class="card">
        <h3>Average Condition</h3>
        <strong>${PORTFOLIO.average_condition}/5</strong>
      </div>
    </div>

    <section class="panel">
      <h2>Welcome to South Weald Water</h2>

      <p>
        Explore a simulated integrated water and wastewater
        utility operating across Kent and Sussex.
      </p>

      <p>
        The platform allows you to investigate asset condition,
        criticality, failure probability, investment decisions
        and
