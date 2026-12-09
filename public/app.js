/*
 South Weald Water
 Virtual Asset Management Sandbox

 Frontend Version: 0.4.0
 Compatible with FastAPI Backend v0.3.0

 All asset and financial information is simulated.
*/

"use strict";

// ============================================================
// DOM HELPERS
// ============================================================

const $ = selector => document.querySelector(selector);

const $$ = selector =>
    Array.from(document.querySelectorAll(selector));

const money = (value, decimals = 1) =>
    `£${Number(value || 0).toFixed(decimals)}m`;

const moneyGBP = value =>
    new Intl.NumberFormat("en-GB", {
        style: "currency",
        currency: "GBP",
        maximumFractionDigits: 0
    }).format(Number(value || 0));

const escapeHTML = value =>
    String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);

const source = type =>
    `<span class="source ${escapeHTML(type)}">
        ${escapeHTML(type)}
    </span>`;

function setText(selector, value) {
    const element = $(selector);
    if (element) element.textContent = value;
}

function setHTML(selector, html) {
    const element = $(selector);
    if (element) element.innerHTML = html;
}

// ============================================================
// APPLICATION STATE
// ============================================================

let assets = [];
let selected = null;
let portfolio = [];

let map = null;
let markers = [];
let simTimer = null;

let financeData = null;
let portfolioData = null;

const START_YEAR = 2026;

// ============================================================
// API CONNECTION
// ============================================================

async function get(endpoint) {

    const response = await fetch(endpoint);

    if (!response.ok) {
        throw new Error(
            `API ${endpoint}: HTTP ${response.status}`
        );
    }

    return response.json();
}

async function optionalGet(endpoint) {

    try {
        return await get(endpoint);
    } catch (error) {
        console.warn(
            "Optional API unavailable:",
            endpoint,
            error.message
        );

        return null;
    }
}

// ============================================================
// NAVIGATION
// ============================================================

function show(tab) {

    $$(".view").forEach(view => {
        view.classList.toggle(
            "active",
            view.id === tab
        );
    });

    $$("nav button").forEach(button => {
        button.classList.toggle(
            "active",
            button.dataset.tab === tab
        );
    });

    if (tab === "map") {

        if (!map) {
            initMap();
        }

        setTimeout(() => {
            if (map) map.resize();
        }, 150);
    }
}

$$("nav button").forEach(button => {

    button.addEventListener("click", () => {
        show(button.dataset.tab);
    });

});

$$("[data-goto]").forEach(button => {

    button.addEventListener("click", () => {
        show(button.dataset.goto);
    });

});

// ============================================================
// ASSET DATA NORMALISATION
// ============================================================

function normaliseAsset(asset) {

    const probability = Number(
        asset.probability_of_failure ??
        asset.failure_probability ??
        0
    );

    const criticality = Number(
        asset.criticality ?? 1
    );

    const riskScore = Number(
        asset.risk_score ??
        probability * criticality
    );

    const replacementCostM = Number(
        asset.replacement_cost_m ??
        (asset.replacement_cost || 0) / 1000000
    );

    const riskCostM = Number(
        asset.risk_cost_m ??
        probability * replacementCostM *
        Math.max(1, criticality) / 5
    );

    let status = "good";

    if (riskScore >= 1.5) {
        status = "critical";
    } else if (riskScore >= 0.6) {
        status = "warning";
    }

    const longitude = Number(
        asset.longitude ??
        asset.geometry?.coordinates?.[0]
    );

    const latitude = Number(
        asset.latitude ??
        asset.geometry?.coordinates?.[1]
    );

    return {
        ...asset,

        id: asset.id,

        name: asset.name,

        asset_type_label:
            asset.asset_type_label ??
            asset.type ??
            "Unknown asset",

        condition_score:
            asset.condition_score ??
            asset.condition ??
            1,

        age_years:
            asset.age_years ??
            asset.age ??
            0,

        probability_of_failure: probability,

        criticality,

        risk_score: riskScore,

        replacement_cost_m: replacementCostM,

        risk_cost_m: riskCostM,

        status,

        geometry: {
            type: "Point",
            coordinates: [
                longitude,
                latitude
            ]
        }
    };
}

// ============================================================
// KPI COMPONENTS
// ============================================================

function kpi(label, value, note) {

    return `
        <div class="kpi">
            <div class="kpi-top">
                <span>${escapeHTML(label)}</span>
                ${source("simulated")}
            </div>

            <strong>${escapeHTML(value)}</strong>

            <small>${escapeHTML(note)}</small>
        </div>
    `;
}

// ============================================================
// ASSET INFORMATION PANEL
// ============================================================

function selectAsset(asset) {

    if (!asset) return;

    selected = asset;

    setHTML("#assetPanel", `
        <div>
            ${source("simulated")}
            ${source("calculated")}
        </div>

        <p class="eyebrow">
            ${escapeHTML(asset.asset_type_label)}
            · ${escapeHTML(asset.id)}
        </p>

        <h2>${escapeHTML(asset.name)}</h2>

        <div class="metric-grid">

            <div>
                <span>Condition</span>
                <b>${asset.condition_score}/5</b>
            </div>

            <div>
                <span>Age</span>
                <b>${asset.age_years} years</b>
            </div>

            <div>
                <span>Annual failure probability</span>
                <b>
                    ${(asset.probability_of_failure * 100)
                        .toFixed(1)}%
                </b>
            </div>

            <div>
                <span>Illustrative risk exposure</span>
                <b>${money(asset.risk_cost_m, 2)}</b>
            </div>

            <div>
                <span>Replacement cost</span>
                <b>${money(asset.replacement_cost_m)}</b>
            </div>

            <div>
                <span>Risk classification</span>
                <b class="${escapeHTML(asset.status)}">
                    ${escapeHTML(asset.status)}
                </b>
            </div>

        </div>

        <button
            id="addAsset"
            class="primary wide"
            type="button"
        >
            Add to investment scenario
        </button>

        <p class="method">
            Synthetic asset information.
            Risk exposure is an illustrative proxy
            and is not a validated engineering assessment.
        </p>
    `);

    const button = $("#addAsset");

    if (button) {
        button.addEventListener("click", () => {
            addAsset(asset);
        });
    }
}

// ============================================================
// INVESTMENT PORTFOLIO
// ============================================================

function addAsset(asset) {

    if (!portfolio.some(
        item => item.asset.id === asset.id
    )) {

        portfolio.push({
            asset,
            action: "refurbish",
            year: 1
        });
    }

    renderPortfolio();
    show("sandbox");
}

function renderPortfolio() {

    const element = $("#portfolio");

    if (!element) return;

    if (!portfolio.length) {

        element.innerHTML = `
            <p class="empty-row">
                Select assets from the Asset Explorer
                to build an investment portfolio.
            </p>
        `;

        return;
    }

    element.innerHTML = portfolio.map((item, index) => `
        <div class="portfolio-item">

            <span>
                <b>${escapeHTML(item.asset.name)}</b>

                <small>
                    ${money(item.asset.risk_cost_m, 2)}
                    illustrative risk exposure
                </small>
            </span>

            <select
                data-i="${index}"
                class="action"
                aria-label="Intervention"
            >
                ${[
                    "inspect",
                    "maintain",
                    "refurbish",
                    "replace"
                ].map(action => `
                    <option
                        value="${action}"
                        ${item.action === action
                            ? "selected"
                            : ""}
                    >
                        ${action}
                    </option>
                `).join("")}
            </select>

            <input
                data-i="${index}"
                class="year"
                type="number"
                min="1"
                max="25"
                value="${item.year}"
                aria-label="Intervention year"
            >

            <button
                data-i="${index}"
                class="remove"
                type="button"
                aria-label="Remove asset"
            >
                Remove
            </button>

        </div>
    `).join("");

    $$(".action").forEach(element => {

        element.addEventListener("change", event => {

            const index = Number(
                event.target.dataset.i
            );

            portfolio[index].action =
                event.target.value;
        });
    });

    $$(".year").forEach(element => {

        element.addEventListener("change", event => {

            const index = Number(
                event.target.dataset.i
            );

            const year = Number(
                event.target.value
            );

            portfolio[index].year =
                Math.min(25, Math.max(1, year || 1));
        });
    });

    $$(".remove").forEach(element => {

        element.addEventListener("click", event => {

            const index = Number(
                event.target.dataset.i
            );

            portfolio.splice(index, 1);

            renderPortfolio();
        });
    });
}

// ============================================================
// INTERACTIVE MAP
// ============================================================

function initMap() {

    const container = $("#assetMap");

    if (!container) return;

    if (map) return;

    if (!window.maplibregl) {

        container.innerHTML = `
            <p>
                MapLibre could not be loaded.
                Check the browser connection.
            </p>
        `;

        return;
    }

    try {

        map = new maplibregl.Map({

            container: "assetMap",

            center: [0.45, 51.0],

            zoom: 8,

            style: {

                version: 8,

                sources: {

                    osm: {

                        type: "raster",

                        tiles: [
                            "https://tile.openstreetmap.org/{z}/{x}/{y}.png"
                        ],

                        tileSize: 256,

                        attribution:
                            "© OpenStreetMap contributors"
                    }
                },

                layers: [
                    {
                        id: "osm",
                        type: "raster",
                        source: "osm"
                    }
                ]
            }
        });

        map.addControl(
            new maplibregl.NavigationControl(),
            "top-right"
        );

        map.on("load", () => {
            addMapMarkers();
            map.resize();
        });

    } catch (error) {

        console.error(
            "Map initialisation failed:",
            error
        );

        container.textContent =
            "Unable to initialise the map: " +
            error.message;
    }
}

function addMapMarkers() {

    if (!map) return;

    markers.forEach(marker => marker.remove());
    markers = [];

    assets.forEach(asset => {

        const coordinates =
            asset.geometry.coordinates;

        if (
            !Number.isFinite(coordinates[0]) ||
            !Number.isFinite(coordinates[1])
        ) {
            return;
        }

        const element =
            document.createElement("button");

        element.type = "button";

        element.className =
            `marker-dot ${asset.status}`;

        element.title = asset.name;

        element.setAttribute(
            "aria-label",
            `View ${asset.name}`
        );

        element.style.cursor = "pointer";

        element.addEventListener("click", () => {
            selectAsset(asset);
        });

        const marker = new maplibregl.Marker({
            element
        })
            .setLngLat(coordinates)
            .addTo(map);

        markers.push(marker);
    });
}

// ============================================================
// PORTFOLIO SUMMARY
// ============================================================

function renderOverview() {

    const totalRisk = assets.reduce(
        (sum, asset) =>
            sum + asset.risk_cost_m,
        0
    );

    setText(
        "#assetCount",
        `${assets.length} water & wastewater assets`
    );

    setText(
        "#portfolioRisk",
        money(totalRisk, 2)
    );

    const annualRevenueM =
        (financeData?.annual_revenue || 0) /
        1000000;

    const annualCapexM =
        (financeData?.annual_capex || 0) /
        1000000;

    const averageCondition =
        portfolioData?.average_condition ??
        0;

    const highRisk =
        portfolioData?.high_risk_assets ??
        0;

    setHTML("#overviewKpis",

        kpi(
            "Annual revenue",
            money(annualRevenueM),
            "Fictional annual baseline"
        ) +

        kpi(
            "Annual CAPEX",
            money(annualCapexM),
            "Illustrative investment budget"
        ) +

        kpi(
            "Average asset condition",
            `${averageCondition}/5`,
            "1 = good, 5 = very poor"
        ) +

        kpi(
            "High-risk assets",
            String(highRisk),
            "Synthetic portfolio classification"
        )
    );

    const topAssets = [...assets]
        .sort(
            (a, b) =>
                b.risk_cost_m - a.risk_cost_m
        )
        .slice(0, 6);

    setHTML("#riskList",

        topAssets.map(asset => `
            <button
                class="risk-item"
                data-id="${escapeHTML(asset.id)}"
                type="button"
            >
                <span>
                    <b>${escapeHTML(asset.name)}</b>

                    <small>
                        ${escapeHTML(asset.asset_type_label)}
                        · condition ${asset.condition_score}
                    </small>
                </span>

                <strong>
                    ${money(asset.risk_cost_m, 2)}
                </strong>
            </button>
        `).join("")
    );

    $$(".risk-item").forEach(button => {

        button.addEventListener("click", () => {

            const asset = assets.find(
                item =>
                    item.id === button.dataset.id
            );

            selectAsset(asset);

            show("map");
        });
    });
}

// ============================================================
// FINANCIAL INFORMATION
// ============================================================

function renderFinance() {

    if (!financeData) return;

    const element = $("#financeSummary");

    if (!element) return;

    element.innerHTML = `
        <h3>Financial Baseline</h3>

        <p>
            Annual revenue:
            ${moneyGBP(financeData.annual_revenue)}
        </p>

        <p>
            Annual OPEX:
            ${moneyGBP(financeData.annual_opex)}
        </p>

        <p>
            Annual CAPEX:
            ${moneyGBP(financeData.annual_capex)}
        </p>

        <p>
            Annual debt service:
            ${moneyGBP(financeData.annual_debt_service)}
        </p>

        <p class="method">
            These figures are fictional and
            do not represent an Ofwat determination.
        </p>
    `;
}

// ============================================================
// SCENARIO SIMULATION
// ============================================================

async function runScenario() {

    const button = $("#runScenario");
    const result = $("#scenarioResult");

    if (!result) return;

    const years = Math.min(
        50,
        Math.max(
            1,
            Number($("#horizon")?.value || 10)
        )
    );

    const budgetM = Math.max(
        0,
        Number($("#budget")?.value || 0)
    );

    const investmentGBP =
        budgetM * 1000000;

    if (button) {
        button.disabled = true;
        button.textContent = "Calculating...";
    }

    result.innerHTML = `
        <p>Running investment simulation...</p>
    `;

    try {

        const response = await get(
            `/api/simulate?years=${years}` +
            `&investment=${investmentGBP}`
        );

        const baselineRisk =
            Number(response.baseline_risk);

        const futureRisk =
            Number(response.future_risk);

        const change =
            Number(response.risk_change);

        result.innerHTML = `
            <div class="card-title">
                <h2>Scenario Results</h2>
                ${source("calculated")}
            </div>

            <div class="score-grid">

                <div>
                    <span>Simulation period</span>
                    <b>${years} years</b>
                </div>

                <div>
                    <span>Investment</span>
                    <b>${money(budgetM)}</b>
                </div>

                <div>
                    <span>Baseline risk</span>
                    <b>${baselineRisk.toFixed(2)}</b>
                </div>

                <div>
                    <span>Future risk</span>
                    <b>${futureRisk.toFixed(2)}</b>
                </div>

                <div>
                    <span>Change in risk</span>
                    <b>${change.toFixed(2)}</b>
                </div>

                <div>
                    <span>Risk reduction</span>
                    <b>
                        ${Number(
                            response.risk_reduction_percent
                        ).toFixed(1)}%
                    </b>
                </div>

            </div>

            <p class="method">
                Illustrative deterministic simulation.

                This model currently evaluates
                total investment and time.

                Asset-specific interventions,
                customer demand and climate controls
                are not yet connected to the calculation.
            </p>
        `;

    } catch (error) {

        console.error(error);

        result.innerHTML = `
            <h2>Simulation error</h2>
            <p>${escapeHTML(error.message)}</p>
        `;

    } finally {

        if (button) {
            button.disabled = false;
            button.textContent =
                "Evaluate integrated scenario";
        }
    }
}

// ============================================================
// SIMULATION TIME CONTROLS
// ============================================================

function stopSimulation() {

    if (simTimer) {
        clearInterval(simTimer);
        simTimer = null;
    }

    setText("#timeBtn", "Run time");
}

function advanceTime() {

    const yearElement = $("#simYear");

    if (!yearElement) return;

    const currentYear =
        Number(yearElement.textContent) ||
        START_YEAR;

    const horizon =
        Number($("#horizon")?.value || 10);

    const maximumYear =
        START_YEAR + horizon;

    if (currentYear >= maximumYear) {

        stopSimulation();
        return;
    }

    yearElement.textContent =
        currentYear + 1;
}

function toggleSimulation() {

    if (simTimer) {

        stopSimulation();
        return;
    }

    setText("#timeBtn", "Pause");

    simTimer = setInterval(
        advanceTime,
        1200
    );
}

function resetSimulation() {

    stopSimulation();

    setText(
        "#simYear",
        String(START_YEAR)
    );
}

// ============================================================
// ENVIRONMENTAL DATA
// ============================================================

function renderEnvironment() {

    setHTML("#eaStatus", `
        <b>Environmental API integration pending</b>
    `);

    setText(
        "#eaCopy",
        "The Environment Agency integration will " +
        "be connected in a future release. " +
        "No live monitoring data is currently displayed."
    );
}

// ============================================================
// GOVERNANCE
// ============================================================

function renderGovernance() {

    setHTML("#requirements", `
        <div class="req-row">
            <b>AM-001</b>
            <span>
                <b>Strategic alignment</b>
                <small>ISO 55000 principles</small>
            </span>
            <span>
                Connect organisational objectives
                to asset management decisions.
            </span>
            <i class="status">Planned</i>
        </div>

        <div class="req-row">
            <b>AM-002</b>
            <span>
                <b>Lifecycle management</b>
                <small>IAM guidance</small>
            </span>
            <span>
                Evaluate whole-life cost,
                risk and performance.
            </span>
            <i class="status">Planned</i>
        </div>

        <div class="req-row">
            <b>AM-003</b>
            <span>
                <b>Asset information</b>
                <small>GFMAM guidance</small>
            </span>
            <span>
                Establish data quality,
                ownership and traceability.
            </span>
            <i class="status">Planned</i>
        </div>
    `);

    setHTML("#dictionary", `
        <details>
            <summary>Asset Register</summary>

            <p>
                Asset ID, type, location,
                age, condition, criticality,
                failure probability and cost.
            </p>

            <small>
                Current data source: Synthetic
            </small>
        </details>
    `);

    setHTML("#regulatory", `
        <details>
            <summary>
                Water Sector Regulatory Framework
            </summary>

            <p>
                The regulatory register will cover
                relevant water quality,
                environmental, economic regulation,
                abstraction and resilience requirements.
            </p>

            <small>
                Detailed legislative verification
                and applicability assessment pending.
            </small>
        </details>
    `);
}

// ============================================================
// APPLICATION INITIALISATION
// ============================================================

async function boot() {

    console.log(
        "South Weald Water frontend v0.4.0 starting"
    );

    try {

        // Only request endpoints that currently exist.

        const [
            assetResponse,
            portfolioResponse,
            financeResponse
        ] = await Promise.all([

            get("/api/assets"),

            get("/api/portfolio"),

            get("/api/finance")
        ]);

        // Convert the existing FastAPI asset schema
        // into the frontend schema.

        assets = (
            assetResponse.assets || []
        ).map(normaliseAsset);

        portfolioData = portfolioResponse;

        financeData = financeResponse;

        console.log(
            `${assets.length} assets loaded`
        );

        renderOverview();

        renderFinance();

        renderEnvironment();

        renderGovernance();

        renderPortfolio();

        if (assets.length) {

            const highestRisk = [...assets]
                .sort(
                    (a, b) =>
                        b.risk_cost_m - a.risk_cost_m
                )[0];

            selectAsset(highestRisk);
        }

        // Map is initialised when Asset Explorer opens.

        const runButton = $("#runScenario");

        if (runButton) {
            runButton.addEventListener(
                "click",
                runScenario
            );
        }

        const timeButton = $("#timeBtn");

        if (timeButton) {
            timeButton.addEventListener(
                "click",
                toggleSimulation
            );
        }

        const resetButton = $("#resetTime");

        if (resetButton) {
            resetButton.addEventListener(
                "click",
                resetSimulation
            );
        }

        console.log(
            "South Weald Water initialised successfully"
        );

    } catch (error) {

        console.error(
            "Application initialisation failed:",
            error
        );

        const main = $("main");

        if (main) {

            main.innerHTML = `
                <article class="card">

                    <h1>Application failed to load</h1>

                    <p>
                        ${escapeHTML(error.message)}
                    </p>

                    <p>
                        Check the FastAPI endpoints:
                    </p>

                    <ul>
                        <li>/api/assets</li>
                        <li>/api/portfolio</li>
                        <li>/api/finance</li>
                    </ul>

                </article>
            `;
        }
    }
}

// ============================================================
// START APPLICATION
// ============================================================

boot();
