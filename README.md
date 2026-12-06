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
  <a href="#selected-projects">Selected projects</a> · <a href="#github-activity">GitHub activity</a> · <a href="#technical-focus">Technical stack</a> · <a href="#education-and-credentials">Credentials</a>
</p>

## Selected projects

Six projects, six original visuals. The notes below each image distinguish release evidence, historical captures, and public demos.

### 01 · [Chicago Building Energy Benchmarking](https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis)

**Reproducible analytics · Python, pandas, SQLite, Jupyter**

<a href="https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis/blob/422541500afe364bd2db4308229afed110dd8c76/docs/assets/social-preview.png"><img src="./assets/thumbnails/chicago-benchmarking-cover.webp" width="700" alt="Original Chicago Building Energy Benchmarking cover with a blue city motif and the study scope: 28,329 property-year records, 2014 to 2023, ten questions, and five metrics" /></a>

*Original ESPOL project cover · [Source at the published revision](https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis/blob/422541500afe364bd2db4308229afed110dd8c76/docs/assets/social-preview.png).*

Our ESPOL team analyzed **28,329 property-year records**, with 30 original variables across 2014–2023, to answer ten analytical questions. I coordinated the project and handled data preparation, validation, documentation, and integration. Kevin Matías Morocho Sani contributed exploration and statistical and visual review; Luis Alberto Luna Arana developed five additional metrics in a separate notebook.

The [portfolio release PR](https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis/pull/15) documents **38/38 local tests** and four notebooks executed in clean kernels. These are recorded local checks, not a remote CI result.

[Notebook guide](https://github.com/Sam-24-dev/chicago-energy-benchmarking-analysis/tree/main/notebooks)

### 02 · [RideFare — Data Engineering & Analytics Pipeline](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline)

**Data contracts and SQL modeling · Polars, Pandera, Parquet, DuckDB, dbt, Next.js**

<a href="https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/blob/117f887416b9cd622447cfe73dc81eb52676f49e/docs/ui/screenshots/phase-6/como-funciona-desktop.png"><img src="./assets/thumbnails/ridefare-phase-6-how-it-works.webp" width="700" alt="Original RideFare Phase 6 documentation screenshot showing the How It Works page and the start of its data lifecycle overview" /></a>

*Phase 6 documentation capture · [Original screenshot](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/blob/117f887416b9cd622447cfe73dc81eb52676f49e/docs/ui/screenshots/phase-6/como-funciona-desktop.png). Not evidence of the current deployed revision.*

The pipeline traces validated source rows through SQL marts to weighted fare aggregates and dashboard exports. The versioned example contains four rides and four weather records: it shows the workflow, not market-wide behavior. The ML component is experimental.

[Versioned README](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/blob/117f887416b9cd622447cfe73dc81eb52676f49e/README.md) · [Editorial closeout PR](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/pull/30) · [Public demo landing page](https://ride-fare-etl-pipeline-web.vercel.app/)

### 03 · [Technology Trend Analysis Platform](https://github.com/Sam-24-dev/Technology-trend-analysis-platform)

**Multi-source ETL · Python, Pandera, DuckDB, Flutter Web**

<a href="https://github.com/Sam-24-dev/Sam-24-dev/blob/ac5c4518f863bc39a86e672049be44993d815fec/assets/thumbnails/tech-trends-preview.png"><img src="./assets/thumbnails/tech-trends-preview.png" width="700" alt="Historical Technology Trends dashboard showing source insights and technology ranking tiles for the May 18 to May 25, 2026 comparison" /></a>

*Historical interface · comparison shown: May 18–25, 2026 (UTC). This is not the current ranking.*

The pipeline brings GitHub, Stack Overflow, and Reddit signals into one dashboard. It validates inputs and keeps each source visible alongside the combined ranking. The dashboard presents historical snapshots, not a live feed.

[Dashboard](https://sam-24-dev.github.io/Technology-trend-analysis-platform/) · [Pipeline architecture](https://github.com/Sam-24-dev/Technology-trend-analysis-platform/blob/06d64655109e7f6a1240486709723556225fdad4/docs/architecture/data-pipeline-architecture.png) · [Refresh history](https://github.com/Sam-24-dev/Technology-trend-analysis-platform/actions)

### 04 · [Ecuador Prioritizer](https://github.com/Sam-24-dev/ecuador-prioritizer)

**Human-in-the-loop applied ML · React, TypeScript, FastAPI, Python**

<a href="https://github.com/Sam-24-dev/ecuador-prioritizer/blob/a86515e4463b93c79a8e8418898c08e804cdf1bf/docs/images/readme/prioritized-results.png"><img src="./assets/thumbnails/ecuador-prioritizer-review-queue.webp" width="624" alt="Original Ecuador Prioritizer screenshot showing two public news items ordered in a queue for human review, with each source visible" /></a>

*Historical pilot capture · August 29, 2026 as displayed · [Original screenshot](https://github.com/Sam-24-dev/ecuador-prioritizer/blob/a86515e4463b93c79a8e8418898c08e804cdf1bf/docs/images/readme/prioritized-results.png). Queue order, not a fact-check verdict.*

I continued this collaborative project as a public pilot that ranks news and claims for human review. Its signals help reviewers decide what to check first, not whether a claim is true. The training data and model bundle are not public.

[Public pilot](https://ecuador-prioritizer.scaizapa.workers.dev/) · [Model card](https://github.com/Sam-24-dev/ecuador-prioritizer/blob/main/docs/MODEL_CARD.md) · [Documented screenshots](https://github.com/Sam-24-dev/ecuador-prioritizer#capturas-del-flujo)

### 05 · [Digital Logic Lab](https://github.com/Sam-24-dev/Logis-Gates-Challenge-Game)

**Interactive software · React, TypeScript, SVG**

<a href="https://github.com/Sam-24-dev/Logis-Gates-Challenge-Game/blob/1c8154770a2fa1a4a48278ba88d511a11d07d06b/documentation/images/readme/01-practica-and-v2.3.1.png"><img src="./assets/thumbnails/digital-logic-lab-v2.3.1.webp" width="592" alt="Digital Logic Lab AND gate lesson showing two active inputs, an active output, and the matching row highlighted in the truth table" /></a>

*Version 2.3.1 demo capture · October 12, 2026 UTC · [Original screenshot](https://github.com/Sam-24-dev/Logis-Gates-Challenge-Game/blob/1c8154770a2fa1a4a48278ba88d511a11d07d06b/documentation/images/readme/01-practica-and-v2.3.1.png).*

An interactive lab for learning digital logic through circuit challenges. Circuit evaluation and the truth table share the same logic, so the interface can explain the result. Version **2.3.1** documented **228 passing tests** in its [October 11, 2026 CI run](https://github.com/Sam-24-dev/Logis-Gates-Challenge-Game/actions/runs/38154439987).

[Try the lab](https://logis-gates-challenge-game.vercel.app/)

### 06 · [Customer Profile Analytics](https://github.com/Sam-24-dev/customer-profile-analytics-powerbi)

**Segmentation and BI storytelling · Python, Power BI, DAX**

<a href="https://github.com/Sam-24-dev/Sam-24-dev/blob/ac5c4518f863bc39a86e672049be44993d815fec/assets/thumbnails/customer-profile-preview.png"><img src="./assets/thumbnails/customer-profile-preview.png" width="688" alt="Original Power BI executive summary with customer filters and charts comparing spending and premium-product participation" /></a>

*Executive summary of the curated Power BI case · [Project source](https://github.com/Sam-24-dev/customer-profile-analytics-powerbi).*

An individually curated portfolio case based on a group bootcamp assignment. It connects reproducible data preparation to a Power BI report on customer segments, spending behavior, and customer value.

[Open the Power BI executive summary][customer-pbi]

## GitHub activity

<a href="https://github.com/Sam-24-dev?tab=overview"><img src="./assets/profile/github-activity-snapshot.svg" width="586" alt="GitHub snapshot: 1,440 contributions, 25 public repositories, 3 days in the ending streak, 55 in the longest streak, and a 12-week activity bar chart." /></a>

**1,440 contributions · 25 public repositories · 3-day streak at snapshot end · 55-day longest streak.** The calendar covers the 52 full weeks ending December 5, 2026 (UTC); the bars show the last 12 weeks. Snapshot collected December 5 at 10:27 p.m. in Guayaquil (December 6 at 03:27 UTC). GitHub can update past dates after collection.

<img src="./assets/profile/github-languages-snapshot.svg" width="586" alt="Jupyter Notebook 40.4 percent, Python 25.1 percent, Dart 18.7 percent, TypeScript 11.5 percent, CSS 2.0 percent, Other 2.3 percent" />

Language snapshot: December 5, 2026 (Guayaquil). Shares are GitHub-reported bytes across the six featured repositories, not proficiency or time spent.

[GitHub profile and pinned work](https://github.com/Sam-24-dev?tab=overview) · [Public repositories](https://github.com/Sam-24-dev?tab=repositories)

<details>
<summary>How the snapshots were measured</summary>

The activity card sums 364 individually dated cells from the [public GitHub contribution calendar](https://github.com/users/Sam-24-dev/contributions), December 7, 2025 through December 5, 2026 (UTC, inclusive). A streak counts consecutive dates with at least one displayed contribution; the ending streak ends on the cutoff date, and the longest streak is the maximum within the window. This may differ from GitHub's page heading. No private repository or activity data was queried; GitHub may display anonymized counts if the account allows them. The public repository count comes from the [GitHub REST user profile](https://api.github.com/users/Sam-24-dev).

Language shares sum the public GitHub Languages API byte counts of the six projects above before rounding. SVG metadata records the source URLs, timestamp and inputs. These cards are dated snapshots, not live rankings.

</details>

<details>
<summary>Show or hide the Contribution Snake</summary>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/profile/github-snake-static.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Sam-24-dev/Sam-24-dev/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/Sam-24-dev/Sam-24-dev/output/github-contribution-grid-snake.svg" width="880" alt="Contribution Snake animated over the GitHub calendar; a static calendar is used when reduced motion is requested" loading="lazy" />
</picture>

The light and dark animations come from this repository's existing <code>output</code> branch. Close this section to hide the animation.

</details>

<details>
<summary>WakaTime · Coding-time snapshot</summary>

<img src="./assets/profile/wakatime-snapshot.svg" width="586" alt="WakaTime last seven days: Other, 7 hours 34 minutes; HTML, 17 minutes." loading="lazy" />

Observed on December 5, 2026 (Guayaquil). The public widget reports a rolling seven-day period and does not expose its exact start and end timestamps. “Other” is the widget's unclassified category. This is separate from GitHub contribution metrics. [Original public widget](https://my-github-stats-woad.vercel.app/api/wakatime?username=Sam24dev&layout=compact&theme=tokyonight&hide_border=true&cache_seconds=1800&v=20260401-1)

</details>

## Technical focus

**Data Engineering**

<img src="./assets/profile/technology-data.svg" width="311" alt="Python, Polars and DuckDB" />

Python · SQL · Polars · pandas · Pandera · Parquet · DuckDB · dbt.

**Backend & Databases**

<img src="./assets/profile/technology-backend.svg" width="350" alt="FastAPI, Django and PostgreSQL" />

FastAPI · Django API contributions · PostgreSQL · MySQL · SQLite.

**Frontend & Software Engineering**

<img src="./assets/profile/technology-frontend.svg" width="342" alt="TypeScript, React and Flutter" />

React · TypeScript · SVG · Next.js · Flutter Web.

**Applied AI & Machine Learning**

<img src="./assets/profile/technology-ml.svg" width="350" alt="scikit-learn, XGBoost and SHAP" />

scikit-learn · XGBoost · SHAP. Human-reviewed ranking and experimental fare modeling, not production accuracy claims.

**Analytics & Business Intelligence**

<img src="./assets/profile/technology-analytics.svg" width="295" alt="Power BI, DAX and Excel" />

Power BI · DAX · Excel · segmentation · KPI definition and reporting.

**Engineering & DevOps**

<img src="./assets/profile/technology-engineering.svg" width="349" alt="Git, GitHub Actions and pytest" />

Git · GitHub Actions · pytest · regression testing · pull requests and reproducibility notes.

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
| [RideFare](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline) | ✅ | ✅ | [✅](https://github.com/Sam-24-dev/RideFare-ETL-Pipeline/blob/master/docs/arquitectura.png) | [✅](https://ride-fare-etl-pipeline-web.vercel.app/) | 2026-10-26 | CLI pipeline · Pandera · DuckDB/dbt · ML artifacts |
| [Technology Trends](https://github.com/Sam-24-dev/Technology-trend-analysis-platform) | ✅ | ✅ | [✅](https://github.com/Sam-24-dev/Technology-trend-analysis-platform/blob/main/docs/architecture/data-pipeline-architecture.png) | [✅](https://sam-24-dev.github.io/Technology-trend-analysis-platform/) | 2026-11-16 | Multi-source ETL · data contracts · scheduled refresh |
| [Customer Profile](https://github.com/Sam-24-dev/customer-profile-analytics-powerbi) | — | — | [✅](https://github.com/Sam-24-dev/customer-profile-analytics-powerbi#readme) | [✅](https://app.powerbi.com/view?r=eyJrIjoiNzE3YmU3ZDktN2M3Yi00ODY5LTk2OTktOGI0NmE3YmU1ZDdiIiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9&pageName=b29252d974b9cb52bd7f) | 2026-04-11 | Python preprocessing · Power BI semantic model |
| [Grocery Sales BI](https://app.powerbi.com/view?r=eyJrIjoiOTk5YTE0MjItZTNiOC00ZmI0LWI1NDUtZDY2ZThjZTYxYmQ0IiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9) | — | — | — | [✅](https://app.powerbi.com/view?r=eyJrIjoiOTk5YTE0MjItZTNiOC00ZmI0LWI1NDUtZDY2ZThjZTYxYmQ0IiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9) | — | Revenue gap analysis · KPI modeling |

<!-- PORTFOLIO-QUALITY:END -->

</details>

[customer-pbi]: https://app.powerbi.com/view?r=eyJrIjoiNzE3YmU3ZDktN2M3Yi00ODY5LTk2OTktOGI0NmE3YmU1ZDdiIiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9&pageName=b29252d974b9cb52bd7f
[grocery-pbi]: https://app.powerbi.com/view?r=eyJrIjoiOTk5YTE0MjItZTNiOC00ZmI0LWI1NDUtZDY2ZThjZTYxYmQ0IiwidCI6ImI3YWY4Y2FmLTgzZDgtNDY0NC04NWFlLTMxN2M1NDUyMjNjMSIsImMiOjR9
