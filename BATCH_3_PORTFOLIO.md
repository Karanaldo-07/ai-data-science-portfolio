# Batch 3 · Karan Sampat Bise

[All 15 projects](README.md) · [Résumé guide](MASTER_RESUME_PROJECT_GUIDE.md) · [Audit and pin recommendations](PORTFOLIO_AUDIT.md) · [Skills matrix](SKILLS_MATRIX.md)

**Five public projects · 26 passing local tests · Five successful workflows · 100 interview questions with answers**

The new work covers stream recovery, incremental warehouse design, equipment life, transit access and controlled model releases. Results below refer to the linked repositories. Each README includes setup commands and a screenshot.

## 11. [Airport Baggage Flow and Delay Monitoring](https://github.com/Karanaldo-07/real-time-streaming-analytics)

A baggage team needs to locate slow conveyors without counting scanner retries as additional bags. Process simulated baggage scans with Kafka, PySpark and PostgreSQL. Track late events, duplicates and belt delays across replayable windows.

**Data** — Original deterministic belt scans · synthetic · MIT

**Tools** — Python, Kafka, PySpark, PostgreSQL, SQLite, Docker Compose, FastAPI, Plotly.

**Evaluation** — 927 simulated messages produced 900 accepted scans, nine duplicates, nine invalid records and nine late arrivals. Replaying all offsets left 18 windows unchanged.

All 90 dwell times above 150 seconds occurred on Transfer. The local in-memory ledger processed 64,664 input records/s with a 0.730 ms median batch of up to 60 records in one run. Timings cover apply and commit only. The distributed path logs processing time separately.

**Verification** — 5 passed with warnings treated as errors · [24ed3d62](https://github.com/Karanaldo-07/real-time-streaming-analytics/commit/24ed3d62e754c29a72a0c6c1b648a0138fd08ef6) · [CI passed](https://github.com/Karanaldo-07/real-time-streaming-analytics/actions/runs/52492209937) · [Screenshot](https://github.com/Karanaldo-07/real-time-streaming-analytics/blob/main/dashboard.png)

Compose verified Kafka, Spark windows, PostgreSQL, dead letters, replay and dashboard. Input is simulated.

**Limits** — Simulated inputs, no production throughput estimate. Spark runs in local mode within the worker. A crash after publishing an exception may repeat its Kafka key. The broker is single-node and the isolated Compose network uses trust authentication. Never expose it. IDs and timestamps cover one fixture day.

**Demo** — Filter by Transfer and inspect the two high-dwell windows. GET /report returns the offline benchmark. The Docker dashboard polls /live every ten seconds.

### Résumé options for Data Engineer, SQL Developer

- Built a three-partition Kafka flow with Spark event windows and PostgreSQL offset checkpoints.
- Reconciled 927 synthetic messages across four receipt states with replay checks.
- Developed an interactive dashboard that isolated 90 delayed scans on one conveyor.

[Résumé](https://github.com/Karanaldo-07/real-time-streaming-analytics/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/real-time-streaming-analytics/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/real-time-streaming-analytics/blob/main/LEARNING_GUIDE.md)

## 12. [Utility Metering Lakehouse and Tariff History](https://github.com/Karanaldo-07/enterprise-data-lakehouse)

A utility analyst must explain why charges changed when meters were corrected after a price revision. Reconcile meter corrections with historical electricity tariffs using incremental ingestion, Parquet, DuckDB and tested dbt models.

**Data** — Original synthetic readings, simulated registry and local rate API · MIT · no utility accounts or real price claims

**Tools** — Python, SQLite, HTTP, JSON, CSV, DuckDB, Parquet, dbt Core, SQL, Plotly, FastAPI.

**Evaluation** — Two batches produced 1,200 meter-days, 22,382 kWh and 223,832 simulated cents. Replaying both inputs reproduced the identical report.

The second load contained 400 new readings and five day-five corrections. One corrected East reading is 21 kWh at eight cents, giving 168 cents even though the new tariff is twelve cents. Daily aggregates reconcile to the fact table. All three dbt quality queries returned no failures.

**Verification** — 5 passed with warnings treated as errors · [37927777](https://github.com/Karanaldo-07/enterprise-data-lakehouse/commit/3792777721756e2a362bd775aef514bf11f4634d) · [CI passed](https://github.com/Karanaldo-07/enterprise-data-lakehouse/actions/runs/52492327495) · [Screenshot](https://github.com/Karanaldo-07/enterprise-data-lakehouse/blob/main/dashboard.png)

dbt rebuilt five models with three data tests per batch. Fabric is a migration plan only.

**Limits** — Synthetic, single-writer demonstration. Batches must arrive in order. No deletion feed, retroactive price amendments or changing meter zones. Silver and Gold commit separately. Fabric and Power BI execution remain unverified.

**Demo** — Switch between East, West and Both. Compare the January 16 step in the price chart with daily kWh. Download the report to inspect tied ranks. The table displays the earliest day for each of the top three ranks.

### Résumé options for Data Engineer, BI Developer, SQL Developer

- Integrated SQLite, CSV, HTTP and JSON change events into a DuckDB lakehouse with Parquet snapshots.
- Built five dbt models with incremental facts and Type 1 and Type 2 dimension handling across 1,200 meter-days.
- Reconciled 22,382 synthetic kWh using SQL tests and reproduced the same report after replay.

[Résumé](https://github.com/Karanaldo-07/enterprise-data-lakehouse/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/enterprise-data-lakehouse/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/enterprise-data-lakehouse/blob/main/LEARNING_GUIDE.md)

## 13. [Turbofan Remaining Life and Inspection Planning](https://github.com/Karanaldo-07/industrial-predictive-maintenance)

Which simulated engines would enter an inspection queue first, and how often does a simple warning rule miss a short remaining life? Estimate remaining cycles from operating histories, benchmark unseen engines and simulate early warnings using NASA C-MAPSS FD001.

**Data** — [NASA Ames C-MAPSS FD001](https://www.kaggle.com/datasets/behrad3d/nasa-cmaps) · A. Saxena and K. Goebel, NASA Prognostics Data Repository (2008). Kaggle lists the release under CC0. Simulated degradation trajectories, no operational aircraft records.

**Tools** — Python, NumPy, pandas, scikit-learn, histogram gradient boosting, Ridge, joblib, FastAPI, Plotly.

**Evaluation** — On 100 unseen test engines, boosting achieved 14.079 cycles MAE and 19.158 cycles RMSE. The median baseline had 39.080 cycles MAE.

At the official endpoints 18 of 19 flags were correct. Seven of 25 engines with at most 30 cycles left were missed. Engine 45 had the largest absolute error at approximately 58.08 cycles, with 55.92 predicted and 114 observed. A second build reproduced the same report.

**Verification** — 5 passed with warnings treated as errors · [971885ae](https://github.com/Karanaldo-07/industrial-predictive-maintenance/commit/971885ae99281f57b7c32e34fab0b00411d98058) · [CI passed](https://github.com/Karanaldo-07/industrial-predictive-maintenance/actions/runs/52492438210) · [Screenshot](https://github.com/Karanaldo-07/industrial-predictive-maintenance/blob/main/dashboard.png)

100 separate simulated test engines. The warning rule missed seven short-life cases.

**Limits** — For education only. Never use for real inspections or aircraft decisions. The simulator covers one FD001 regime. Fitting targets and predictions are capped at 125, below 11 true endpoint labels. Feature substitution can produce implausible inputs. Priority is an ordering rule, not a calibrated failure probability.

**Demo** — Select engine 45, compare its forecast with the endpoint and inspect the median substitutions. POST /predict takes cycle and history. Supply the last ten consecutive rows ending at that cycle, or the complete shorter prefix. Each row follows the sensors array in report.json. POST /batch accepts 1–16 histories. The reproduction test constructs a real request from test unit 1.

### Résumé options for Machine Learning Engineer, Data Scientist

- Built 43 causal features from multivariate C-MAPSS telemetry across 20,631 training cycles.
- Benchmarked three regressors on separate engine fleets and measured 14.079 cycles MAE for gradient boosting.
- Implemented FastAPI batch inference, feature sensitivity analysis and a 30-cycle warning simulation.

[Résumé](https://github.com/Karanaldo-07/industrial-predictive-maintenance/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/industrial-predictive-maintenance/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/industrial-predictive-maintenance/blob/main/LEARNING_GUIDE.md)

## 14. [Bengaluru Metro Demand and Station Access](https://github.com/Karanaldo-07/urban-mobility-intelligence)

Which stations concentrate departures, where are the busiest directional pairs and which catchments have little overlap with the rest of the system? Map hourly metro journeys, directional demand and station catchment overlap in Bengaluru using spatial SQL and projected coordinates.

**Data** — Vivek Matthew · [Namma Metro hourly ridership](https://github.com/Vonter/bmrcl-ridership-hourly) via BMRCL RTI and [unofficial BMRCL GTFS](https://github.com/Vonter/bmrcl-gtfs) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). BMRCL retains rights to individual contents. Derived database and report data offered under ODbL. Source versions and conversion code are included.

**Tools** — Python, DuckDB Spatial, spatial SQL, Parquet, pandas, pyproj, Shapely, scikit-learn DBSCAN, FastAPI, Plotly.

**Evaluation** — Across 1–18 August 2025 the feed recorded 12,059,475 journeys. The 19:00 hour accounted for 1,115,761. The union of 800 m station buffers measured 128.9 km².

Majestic had the most recorded origins. Benniganahalli to Majestic was the largest distinct directional pair at 44,477 journeys. Review evening access at the largest origins, then collect platform and street counts before changing capacity. A second build reproduced the same report.

**Verification** — 5 passed with warnings treated as errors · [f8e42db7](https://github.com/Karanaldo-07/urban-mobility-intelligence/commit/f8e42db7c40a4ef8a54ef874decfa303a57d0ba3) · [CI passed](https://github.com/Karanaldo-07/urban-mobility-intelligence/actions/runs/52492450646) · [Screenshot](https://github.com/Karanaldo-07/urban-mobility-intelligence/blob/main/dashboard.png)

18 observation days. Geography comes from a later snapshot. No live service inference.

**Limits** — The unofficial GTFS version is dated 5 December 2026, later than the observation period. Station points and straight segments lack surveyed accuracy. Buffers ignore barriers, service availability, entrances and population. No walking times, actual paths, train loads, live traffic or citywide mode share can be inferred.

**Demo** — Choose Benniganahalli, select 19:00 and switch between the heatmap and station clusters. Click a station to see its complete hourly profile and five busiest destinations. The hour changes the map demand layer. The destination table and headline totals cover all hours. Export the JSON report.

### Résumé options for Data Analyst, Geospatial Analyst

- Analyzed 1,273,629 hourly Bengaluru metro station-pair observations using DuckDB and Parquet.
- Matched all 83 origins to GTFS points and measured 128.9 km² of combined 800 m catchments.
- Built an interactive Plotly atlas with directional demand rankings, DBSCAN clusters and hourly heatmaps.

[Résumé](https://github.com/Karanaldo-07/urban-mobility-intelligence/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/urban-mobility-intelligence/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/urban-mobility-intelligence/blob/main/LEARNING_GUIDE.md)

## 15. [Model Release and Drift Monitoring for Digit Recognition](https://github.com/Karanaldo-07/mlops-model-monitoring-platform)

When scanner contrast changes, can an operator detect degraded digit classifications, evaluate a replacement and reverse the release? Track digit classifiers in MLflow, detect simulated input and prediction drift, approve version changes and verify FastAPI rollback.

**Data** — E. Alpaydin and C. Kaynak · [UCI Optical Recognition of Handwritten Digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [scikit-learn copy](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html) contains the original 1,797 test observations. This project makes its own split and derives low-contrast versions.

**Tools** — Python, scikit-learn, MLflow Tracking and Model Registry, SQLite, FastAPI, Docker, GitHub Actions, Plotly.

**Evaluation** — On 300 separate holdout images, shifted accuracy was 83.7% for the baseline and 99.0% for the approved challenger. Clean accuracy changed from 99.3% to 99.0%. The rollback probe matched.

Brightness stayed shifted even when accuracy recovered. The pipeline leaves the input warning visible without triggering another release. A fresh run matched all non-timing results. Latency includes alias resolution and batch scoring, excluding HTTP transport, database logging and feedback.

**Verification** — 6 passed with warnings treated as errors · [314611d7](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/commit/314611d7526107bc3eed1ac6b99095f005bf5df9) · [CI passed](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/actions/runs/52492223604) · [Screenshot](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/blob/main/dashboard.png)

Two model releases in MLflow. The artificial shift is known. Staging is disposable.

**Limits** — Local policy approval with one writer. The rollback deliberately restores the weaker model. The demonstration uses a known artificial perturbation with immediate simulated label delivery and no writer-level split. It cannot establish resilience to other scanners or unseen writers. Use only trusted local artifacts. No authentication or commercial hosting.

**Demo** — Select the three dashboard windows. The sidebar polls the active version. GET /health verifies availability and GET /monitor returns up to 300 recent rows as aggregate statistics. POST /predict takes a pixels array of 64 values from zero to 16. POST /batch accepts 1–100 objects. Submit an array of id and digit pairs to POST /feedback once per prediction.

### Résumé options for MLOps Engineer, ML Engineer, Python Developer

- Tracked two SVM model versions, training parameters, dataset fingerprints and artifacts in a local MLflow registry.
- Measured 83.7% baseline and 99.0% challenger accuracy on 300 artificially dimmed holdout images.
- Built FastAPI batch scoring, delayed-label monitoring and policy-driven retraining with a verified rollback probe.

[Résumé](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/blob/main/LEARNING_GUIDE.md)


## Additional release checks

Project 11 passed its distributed recovery run after broker-volume ownership and dashboard readiness fixes. Its 927 input messages were simulated. Project 12 reproduced the same report on replay. Project 13 reproduced its benchmark with a fixed seed. Project 14 exactly matched all station names and reproduced the spatial report. Project 15 repeated all non-timing metrics in a fresh directory and a separate 20-point gain policy rejected version 2 while retaining version 1.

For citation and reuse, see each project README. The [Bengaluru atlas](https://github.com/Karanaldo-07/urban-mobility-intelligence) uses station geography © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) under ODbL.
