<h1 align="center">Samir Leonardo Caizapasto Hernández</h1>

<p align="center">
  <strong>Data Engineering &amp; Analytics | Applied ML &amp; Software Engineering</strong><br />
  From raw data to reliable systems and meaningful decisions.
</p>

<p align="center">
  Guayaquil, Ecuador · Open to internships, trainee programs, and junior roles.
</p>

<p align="center">
  <a href="https://portafolio-samir-tau.vercel.app/"><img src="./assets/profile/contact-portfolio.svg" width="108" alt="Open my portfolio" /></a>
  <a href="https://www.linkedin.com/in/samir-caizapasto/"><img src="./assets/profile/contact-linkedin.svg" width="108" alt="View my LinkedIn profile" /></a>
  <a href="mailto:samir.leonardo.caizapasto04@gmail.com"><img src="./assets/profile/contact-email.svg" width="86" alt="Send me an email" /></a>
</p>

<p align="center">
  <img src="./assets/banners/profile-banner-v2.webp" width="1012" alt="Isometric data flow from scattered inputs through validation and structured models to an analytics dashboard" />
</p>

<p align="center">
  <a href="#selected-projects">Projects</a> · <a href="#technical-stack">Stack</a> · <a href="#contributions-and-additional-work">Contributions</a> · <a href="#education-and-credentials">Credentials</a> · <a href="#github-activity">Activity</a>
</p>

## Selected projects

### 01 · [Chicago Building Energy Benchmarking](https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis)

**Reproducible analytics · Python, pandas, SQLite, Jupyter**

<a href="https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis/blob/422541500afe364bd2db4308229afed110dd8c76/docs/assets/social-preview.png"><img src="./assets/thumbnails/chicago-benchmarking-cover.webp" width="700" alt="Original Chicago Building Energy Benchmarking cover with a blue city motif and the study scope: 28,329 property-year records, 2014 to 2023, ten questions, and five metrics" /></a>

Our ESPOL team analyzed **28,329 property-year records** (2014–2023; 30 variables) to answer ten questions. I coordinated the work and handled data preparation, validation, documentation, and integration. Kevin Matías Morocho Sani contributed exploration and statistical and visual review; Luis Alberto Luna Arana developed five additional metrics.

[Cover source](https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis/blob/422541500afe364bd2db4308229afed110dd8c76/docs/assets/social-preview.png) · [Notebooks](https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis/tree/main/notebooks) · [Release PR: 38/38 local tests and four clean-kernel notebooks](https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis/pull/15)

### 02 · [RideFare — Data Engineering & Analytics Pipeline](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline)

**Data contracts and SQL modeling · Polars, Pandera, Parquet, DuckDB, dbt, Next.js**

<a href="https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/blob/117f887416b9cd622447cfe73dc81eb52676f49e/docs/ui/screenshots/phase-6/como-funciona-desktop.png"><img src="./assets/thumbnails/ridefare-phase-6-how-it-works.webp" width="700" alt="Original RideFare Phase 6 documentation screenshot showing the How It Works page and the start of its data lifecycle overview" /></a>

Validated rows flow through SQL marts to weighted fare aggregates and dashboard exports. The versioned example uses **four rides and four weather records** to demonstrate the pipeline, not market behavior. Fare ML is experimental. The manually deployed revision `97677446` passed CI and Ubuntu build/transfer validation.

[Phase 6 screenshot, not the current deployment](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/blob/117f887416b9cd622447cfe73dc81eb52676f49e/docs/ui/screenshots/phase-6/como-funciona-desktop.png) · [Versioned README](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/blob/3a276ecfc91d0273f1002c355cfb754e81136d9d/README.md) · [CI evidence](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/actions/runs/47594578388) · [Ubuntu validation](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/actions/runs/47597524004) · [Demo](https://ride-fare-etl-pipeline-web.vercel.app/)

### 03 · [Technology Trend Analysis Platform](https://github.com/Sam-24-dev/Technology-trend-analysis-platform)

**Multi-source ETL · Python, Pandera, DuckDB, Flutter Web**

<a href="https://github.com/Sam-24-dev/Sam-24-dev/blob/ac5c4518f863bc39a86e672049be44993d815fec/assets/thumbnails/tech-trends-preview.png"><img src="./assets/thumbnails/tech-trends-preview.png" width="700" alt="Historical Technology Trends dashboard showing source insights and technology ranking tiles for the May 18 to May 25, 2026 comparison" /></a>

Validated GitHub, Stack Overflow, and Reddit signals remain visible alongside the combined ranking. The dashboard uses snapshots, not a live feed; the image shows **May 18–25, 2026 (UTC)**.

[Screenshot source](https://github.com/Sam-24-dev/Sam-24-dev/blob/ac5c4518f863bc39a86e672049be44993d815fec/assets/thumbnails/tech-trends-preview.png) · [Dashboard](https://sam-24-dev.github.io/Technology-trend-analysis-platform/) · [Pipeline](https://github.com/Sam-24-dev/Technology-trend-analysis-platform/blob/06d64655109e7f6a1240486709723556225fdad4/docs/architecture/data-pipeline-architecture.png) · [Refresh history](https://github.com/Sam-24-dev/Technology-trend-analysis-platform/actions)

### 04 · [Ecuador Prioritizer](https://github.com/Sam-24-dev/ecuador-prioritizer)

**Human-in-the-loop applied ML · React, TypeScript, FastAPI, Python**

<a href="https://github.com/Sam-24-dev/ecuador-prioritizer/blob/a86515e4463b93c79a8e8418898c08e804cdf1bf/docs/images/readme/prioritized-results.png"><img src="./assets/thumbnails/ecuador-prioritizer-review-queue.webp" width="624" alt="Original Ecuador Prioritizer screenshot showing two public news items ordered in a queue for human review, with each source visible" /></a>

I continued this collaborative project as a public pilot that ranks news and claims for human review, not for fact-check verdicts. The training data and model bundle are not public.

[Pilot screenshot: August 29, 2026 as displayed](https://github.com/Sam-24-dev/ecuador-prioritizer/blob/a86515e4463b93c79a8e8418898c08e804cdf1bf/docs/images/readme/prioritized-results.png) · [Public pilot](https://ecuador-prioritizer.scaizapa.workers.dev/) · [Model card](https://github.com/Sam-24-dev/ecuador-prioritizer/blob/main/docs/MODEL_CARD.md) · [Documented screenshots](https://github.com/Sam-24-dev/ecuador-prioritizer#capturas-del-flujo)

### 05 · [Digital Logic Lab](https://github.com/Sam-24-dev/Logis-Gates-Challenge-Game)

**Interactive software · React, TypeScript, SVG**

<a href="https://github.com/Sam-24-dev/Logis-Gates-Challenge-Game/blob/1c8154770a2fa1a4a48278ba88d511a11d07d06b/documentation/images/readme/01-practica-and-v2.3.1.png"><img src="./assets/thumbnails/digital-logic-lab-v2.3.1.webp" width="592" alt="Digital Logic Lab AND gate lesson showing two active inputs, an active output, and the matching row highlighted in the truth table" /></a>

Circuit challenges use the same logic for evaluation and truth tables, so learners can see why an output changed. Version **2.3.1** passed [228 tests in CI on October 11, 2026](https://github.com/Sam-24-dev/Logis-Gates-Challenge-Game/actions/runs/38154439987).

[Demo screenshot: October 12, 2026 (UTC)](https://github.com/Sam-24-dev/Logis-Gates-Challenge-Game/blob/1c8154770a2fa1a4a48278ba88d511a11d07d06b/documentation/images/readme/01-practica-and-v2.3.1.png) · [Try the lab](https://logis-gates-challenge-game.vercel.app/)

### 06 · [Customer Profile Analytics](https://github.com/Sam-24-dev/customer-profile-analytics-powerbi)

**Segmentation and BI storytelling · Python, Power BI, DAX**

<a href="https://github.com/Sam-24-dev/Sam-24-dev/blob/ac5c4518f863bc39a86e672049be44993d815fec/assets/thumbnails/customer-profile-preview.png"><img src="./assets/thumbnails/customer-profile-preview.png" width="688" alt="Original Power BI executive summary with customer filters and charts comparing spending and premium-product participation" /></a>

An individually curated case from a group bootcamp assignment. Reproducible data preparation feeds a Power BI report on customer segments, spending, and value.

[Screenshot source](https://github.com/Sam-24-dev/Sam-24-dev/blob/ac5c4518f863bc39a86e672049be44993d815fec/assets/thumbnails/customer-profile-preview.png) · [Power BI executive summary][customer-pbi]

## Technical stack

**Data Engineering**

<img src="./assets/profile/technology-data.svg" width="311" alt="Python, Polars and DuckDB" />

SQL · pandas · Pandera · Parquet · dbt

**Backend & Databases**

<img src="./assets/profile/technology-backend.svg" width="350" alt="FastAPI, Django and PostgreSQL" />

Django API contributions · MySQL · SQLite

**Frontend & Software Engineering**

<img src="./assets/profile/technology-frontend.svg" width="342" alt="TypeScript, React and Flutter" />

SVG · Next.js

**Applied AI & Machine Learning**

<img src="./assets/profile/technology-ml.svg" width="350" alt="scikit-learn, XGBoost and SHAP" />

Human-reviewed ranking · experimental fare modeling

**Analytics & Business Intelligence**

<img src="./assets/profile/technology-analytics.svg" width="295" alt="Power BI, DAX and Excel" />

Segmentation · KPI definition and reporting

**Engineering & DevOps**

<img src="./assets/profile/technology-engineering.svg" width="349" alt="Git, GitHub Actions and pytest" />

Regression testing · pull requests · reproducibility notes

Brand glyphs are from [Simple Icons](https://github.com/simple-icons/simple-icons/tree/729dbe463529b4a7c692443dc9df7de3360736c3). Diamonds are generic labels, not brand logos.

## Contributions and additional work

- [**DistriBonilla** · PR #26](https://github.com/anzagood1/Distribonilla/pull/26) · corrected a PostgreSQL inventory update path and added regression coverage in a collaborative project.
- [**FreelanceFlow** · PR #195](https://github.com/Sam-24-dev/freelanceflow/pull/195) · implemented server-authoritative service edits, merged into the Phase 2 feature branch.
- [**Grocery Sales BI** · Power BI][grocery-pbi] · identified an approximately **$16.66K gap** between the highest and lowest seller totals, not recovered revenue.
- [**Rice Crop Analytics**](https://github.com/Sam-24-dev/Analisis-Cultivo-Arroz) · modeled a recovery scenario from a **−5.58%** baseline ROI to a **+15% target** (+20.58 percentage points); the target was not an observed outcome.
- [**eSports Analytics Dashboard**](https://github.com/Sam-24-dev/eSports-Analytics-Dashboard) · Python ETL, JSON data contracts, and a dashboard that separates historical metrics from experimental player projections.
- [**Data center cooling benchmark**](https://github.com/Sam-24-dev/datacenter-cooling-benchmark) · ESPOL team research in progress. Workload and weather inputs are characterized; simulation and controller evaluation remain pending.

## Education and credentials

**Computer Engineering** · [Escuela Superior Politécnica del Litoral (ESPOL)](https://www.fiec.espol.edu.ec/es/carreras-de-grado/computacion)

**Professional certifications**

<img src="./assets/profile/certificate-index.svg" width="380" alt="Credential guide: Microsoft PL-300, Microsoft Office Specialist Excel and DataCamp Data Analyst Associate." />

- [Microsoft Certified: Power BI Data Analyst Associate (PL-300)](https://learn.microsoft.com/en-us/users/samirleonardocaizapastohernandez-2266/credentials/a021695b53220029) · Apr 2026
- [Microsoft Office Specialist: Excel Associate (Microsoft 365 Apps)](https://www.credly.com/badges/7ba4ed36-3918-4cc3-9661-8fa869b022ed) · Mar 2026
- [DataCamp Data Analyst Associate](https://www.datacamp.com/certificate/DAA0019896448643) · Mar 2026

**Training and participation**

- [Data-Driven Decisions Specialist](https://www.acreditta.com/credential/9a908bad-12b0-4134-99ea-06ca940a92e3?resource_type=badge&resource=9a908bad-12b0-4134-99ea-06ca940a92e3) · Coding Bootcamps ESPOL; [ETL and ELT in Python](https://www.datacamp.com/statement-of-accomplishment/course/cf1b953a1835bd22e0acf97bf28d289ffc151ed2?raw=1) · DataCamp coursework.
- [GCI World](https://weblab.t.u-tokyo.ac.jp/en/lecture/gci/) · Admitted to the program at the Matsuo–Iwasawa Laboratory, The University of Tokyo.
- [NASA Space Apps Challenge 2025](https://portafolio-samir-tau.vercel.app/certificates/nasa-space-apps-2025.pdf) · Galactic Problem Solver participant.

<details>
<summary>Legacy project index — configured indicators</summary>

CI/CD and Tests reflect configured flags, not workflow results. Docs and Demo indicate configured links, not verified availability. Last update reflects the repository push date when available, not dataset freshness.

<!-- PORTFOLIO-QUALITY:START -->

| Project | CI/CD | Tests | Docs | Demo | Last update | Signal |
|:--|:--:|:--:|:--:|:--:|:--:|:--|
| [RideFare](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline) | ✅ | ✅ | [✅](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/blob/master/docs/arquitectura.png) | [✅](https://ride-fare-etl-pipeline-web.vercel.app/) | 2026-12-06 | CLI pipeline · Pandera · DuckDB/dbt · ML artifacts |
| [Technology Trends](https://github.com/Sam-24-dev/Technology-trend-analysis-platform) | ✅ | ✅ | [✅](https://github.com/Sam-24-dev/Technology-trend-analysis-platform/blob/main/docs/architecture/data-pipeline-architecture.png) | [✅](https://sam-24-dev.github.io/Technology-trend-analysis-platform/) | 2026-12-26 | Multi-source ETL · data contracts · scheduled refresh |
| [Customer Profile](https://github.com/Sam-24-dev/customer-profile-analytics-powerbi) | — | — | [✅](https://github.com/Sam-24-dev/customer-profile-analytics-powerbi#readme) | [✅](https://app.powerbi.com/view?r=eyJrIjoiNzE3YmU3ZDktN2M3Yi00ODY5LTk2OTktOGI0NmE3YmU1ZDdiIiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9&pageName=b29252d974b9cb52bd7f) | 2026-04-11 | Python preprocessing · Power BI semantic model |
| [Grocery Sales BI](https://app.powerbi.com/view?r=eyJrIjoiOTk5YTE0MjItZTNiOC00ZmI0LWI1NDUtZDY2ZThjZTYxYmQ0IiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9) | — | — | — | [✅](https://app.powerbi.com/view?r=eyJrIjoiOTk5YTE0MjItZTNiOC00ZmI0LWI1NDUtZDY2ZThjZTYxYmQ0IiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9) | — | Revenue gap analysis · KPI modeling |

<!-- PORTFOLIO-QUALITY:END -->

</details>

## GitHub activity

<!-- SIGNAL-DESK-STATS:START -->

<a href="https://github.com/Sam-24-dev?tab=overview"><img src="./assets/profile/github-activity-snapshot.svg" width="586" alt="1,569 contributions, 25 public repositories; 9-day ending streak, 55-day longest streak. Calendar through 29 Dec 2026 UTC." /></a>

<img src="./assets/profile/github-languages-snapshot.svg" width="586" alt="Jupyter Notebook 35.6%, Python 31.9%, Dart 17.8%, TypeScript 10.1%, JavaScript 1.9%, Other 2.8%. Byte shares, not proficiency." />

**Calendar:** 31 Dec 2025 – 29 Dec 2026 (UTC, inclusive). **Collected:** 30 Dec 2026 09:34 Guayaquil / 30 Dec 2026 14:34 UTC. GitHub may revise past dates. [Sources and methodology](./docs/profile-stats.md)

### Contribution Snake

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/github-snake-static.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Sam-24-dev/Sam-24-dev/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/Sam-24-dev/Sam-24-dev/output/github-contribution-grid-snake.svg" width="880" alt="Contribution Snake over the GitHub calendar. Reduced-motion view: static calendar through 29 Dec 2026 UTC." loading="lazy" />
</picture>

[View the static calendar](./assets/profile/github-snake-static.svg)

<!-- SIGNAL-DESK-STATS:END -->

<details>
<summary>WakaTime · Coding-time snapshot</summary>

<img src="./assets/profile/wakatime-snapshot.svg" width="586" alt="WakaTime last seven days: Other, 7 hours 34 minutes; HTML, 17 minutes." loading="lazy" />

Historical capture: December 5, 2026 (Guayaquil). The widget does not expose exact dates; “Other” is unclassified coding time. [Public widget](https://my-github-stats-woad.vercel.app/api/wakatime?username=Sam24dev&layout=compact&theme=tokyonight&hide_border=true&cache_seconds=1800&v=20260401-1)

</details>

[customer-pbi]: https://app.powerbi.com/view?r=eyJrIjoiNzE3YmU3ZDktN2M3Yi00ODY5LTk2OTktOGI0NmE3YmU1ZDdiIiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9&pageName=b29252d974b9cb52bd7f
[grocery-pbi]: https://app.powerbi.com/view?r=eyJrIjoiOTk5YTE0MjItZTNiOC00ZmI0LWI1NDUtZDY2ZThjZTYxYmQ0IiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9
