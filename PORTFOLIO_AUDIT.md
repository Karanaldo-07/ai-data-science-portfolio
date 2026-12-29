# Portfolio verification report

[Directory](README.md) · [Role guide](MASTER_RESUME_PROJECT_GUIDE.md) · [Skills](SKILLS_MATRIX.md)

This audit covers the exact 15 revisions below. Each repository was public and had a description, topics, an architecture diagram, a rendered README with a running application screenshot, a license, an evaluation report and three preparation guides. The screenshot files in this index matched the public repository bytes. The local column counts tests run with warnings treated as errors. Hosted counts cover the standard test job. Docker repeats are listed separately. The linked Actions runs passed at the recorded revisions.

| Project | Revision | Local | Hosted | Interpretation |
|---|---|---:|---|---|
| 1. [Fraud](https://github.com/Karanaldo-07/banking-fraud-intelligence) | [1c762f43](https://github.com/Karanaldo-07/banking-fraud-intelligence/commit/1c762f4388e5c02de19d630779c171137c7da8b0) | 5 | [4 passed, 1 skipped](https://github.com/Karanaldo-07/banking-fraud-intelligence/actions/runs/52492156826) | Rare-event queue. Two days of anonymized transactions limit generalization. |
| 2. [Demand](https://github.com/Karanaldo-07/supply-chain-demand-intelligence) | [506729d8](https://github.com/Karanaldo-07/supply-chain-demand-intelligence/commit/506729d8edd4e8f862124a5ef0ab77722660b112) | 5 | [5 passed](https://github.com/Karanaldo-07/supply-chain-demand-intelligence/actions/runs/52492238099) | Weekly forecasts. Smoothing had lower holdout MAE than the selected trees. |
| 3. [Credit](https://github.com/Karanaldo-07/explainable-credit-risk) | [0c65e094](https://github.com/Karanaldo-07/explainable-credit-risk/commit/0c65e094a31330e8cc39f0f227f79d4fe7c281d3) | 5 | [4 passed, 1 skipped](https://github.com/Karanaldo-07/explainable-credit-risk/actions/runs/52492171269) | Calibration analysis. Historical cohort only. No credit approval use. |
| 4. [Hiring](https://github.com/Karanaldo-07/job-market-intelligence) | [132e8433](https://github.com/Karanaldo-07/job-market-intelligence/commit/132e8433bcdb35e21554ea009633461c8038f633) | 5 | [5 passed](https://github.com/Karanaldo-07/job-market-intelligence/actions/runs/52492254812) | Power BI Desktop checks and DuckDB totals. Regional salary coverage is selective. |
| 5. [Experiments](https://github.com/Karanaldo-07/marketing-experiment-intelligence) | [dce66aeb](https://github.com/Karanaldo-07/marketing-experiment-intelligence/commit/dce66aebd251293c62f10977e0f2350fcca6c9eb) | 6 | [6 passed](https://github.com/Karanaldo-07/marketing-experiment-intelligence/actions/runs/52492271220) | Benchmark inference. Sampled campaign data cannot establish original financial impact. |
| 6. [Appointments](https://github.com/Karanaldo-07/healthcare-appointment-intelligence) | [f8bb3b75](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/commit/f8bb3b752a727e16e3bb873d9a2062d774b62f4e) | 5 | [4 passed, 1 skipped](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/actions/runs/52492182370) | Attendance risk only. No clinical validation. The full-day view is retrospective. |
| 7. [Feedback](https://github.com/Karanaldo-07/customer-feedback-intelligence) | [2ffdb782](https://github.com/Karanaldo-07/customer-feedback-intelligence/commit/2ffdb782338cd58bbc9000e86c406d9b996aa2c9) | 5 | [4 passed, 1 skipped](https://github.com/Karanaldo-07/customer-feedback-intelligence/actions/runs/52492284857) | 1,000 later reviews. Stars are weak labels. TF-IDF outperformed the frozen encoder. |
| 8. [Documents](https://github.com/Karanaldo-07/intelligent-document-processing) | [7ec89156](https://github.com/Karanaldo-07/intelligent-document-processing/commit/7ec89156069e7b64a19353bb4216549e357007f4) | 6 | [6 passed](https://github.com/Karanaldo-07/intelligent-document-processing/actions/runs/52492300176) | Synthetic OCR suite. Twelve additional layouts yielded 82 of 84 correct fields. |
| 9. [Analyst](https://github.com/Karanaldo-07/multi-agent-data-analyst) | [f0c1f472](https://github.com/Karanaldo-07/multi-agent-data-analyst/commit/f0c1f4720822ac4756284e0ce2d394e5a6502d75) | 7 | [6 passed, 1 skipped](https://github.com/Karanaldo-07/multi-agent-data-analyst/actions/runs/52492313033) | Constrained LangGraph workflow. Four encoder cases and ten grammar cases. No generative agent claim. |
| 10. [Movies](https://github.com/Karanaldo-07/hybrid-recommendation-engine) | [eec54634](https://github.com/Karanaldo-07/hybrid-recommendation-engine/commit/eec54634b613a1998e7545d19b36e538f4655cd0) | 7 | [7 passed](https://github.com/Karanaldo-07/hybrid-recommendation-engine/actions/runs/52492197857) | 93 returning viewers. Coverage rose while genre diversity fell. |
| 11. [Streaming](https://github.com/Karanaldo-07/real-time-streaming-analytics) | [24ed3d62](https://github.com/Karanaldo-07/real-time-streaming-analytics/commit/24ed3d62e754c29a72a0c6c1b648a0138fd08ef6) | 5 | [5 passed](https://github.com/Karanaldo-07/real-time-streaming-analytics/actions/runs/52492209937) | Compose verified Kafka, Spark windows, PostgreSQL, dead letters, replay and dashboard. Input is simulated. |
| 12. [Lakehouse](https://github.com/Karanaldo-07/enterprise-data-lakehouse) | [37927777](https://github.com/Karanaldo-07/enterprise-data-lakehouse/commit/3792777721756e2a362bd775aef514bf11f4634d) | 5 | [5 passed](https://github.com/Karanaldo-07/enterprise-data-lakehouse/actions/runs/52492327495) | dbt rebuilt five models with three data tests per batch. Fabric is a migration plan only. |
| 13. [Engine life](https://github.com/Karanaldo-07/industrial-predictive-maintenance) | [971885ae](https://github.com/Karanaldo-07/industrial-predictive-maintenance/commit/971885ae99281f57b7c32e34fab0b00411d98058) | 5 | [4 passed, 1 skipped](https://github.com/Karanaldo-07/industrial-predictive-maintenance/actions/runs/52492438210) | 100 separate simulated test engines. The warning rule missed seven short-life cases. |
| 14. [Metro](https://github.com/Karanaldo-07/urban-mobility-intelligence) | [f8e42db7](https://github.com/Karanaldo-07/urban-mobility-intelligence/commit/f8e42db7c40a4ef8a54ef874decfa303a57d0ba3) | 5 | [5 passed](https://github.com/Karanaldo-07/urban-mobility-intelligence/actions/runs/52492450646) | 18 observation days. Geography comes from a later snapshot. No live service inference. |
| 15. [MLOps](https://github.com/Karanaldo-07/mlops-model-monitoring-platform) | [314611d7](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/commit/314611d7526107bc3eed1ac6b99095f005bf5df9) | 6 | [6 passed](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/actions/runs/52492223604) | Two model releases in MLflow. The artificial shift is known. Staging is disposable. |

## FastAPI TestClient verification

A strict import reproduced the Starlette warning in 13 of 15 local environments. Customer feedback and the data analyst already had httpx2 installed. All 15 projects now declare `httpx2==2.18.4` directly. Each `pytest.ini` makes `StarletteDeprecationWarning` an error. The fraud suite failed at collection under that rule before the new dependency was installed.

- **Local** — All 82 tests passed without skips or warnings using `python -m pytest -q -W error -p no:cacheprovider`. Each environment passed dependency checks and imported TestClient with the httpx2 backend.
- **GitHub Actions** — All 15 workflows passed. Standard jobs recorded 76 passes and six skips for missing fitted models or encoders in fraud, credit, appointments, feedback, the data analyst and engine life. Those six passed locally. The Docker runs also covered the first three after training.
- **Docker** — Six Linux jobs repeated 33 tests inside the images. All passed. No TestClient deprecation appeared in any of the 21 hosted job logs. Docker was unavailable on the local Windows host.

## Verification boundaries

- The local suites used existing fitted artifacts where required. Earlier browser checks covered desktop interaction and narrow layouts. This dependency update did not repeat the browser checks.
- The newer streaming and MLOps workflows ran live disposable containers. No commercial service was deployed. The Power BI report in Hiring was refreshed during Batch 1. The later utility model definition was checked against DuckDB column names. It was not refreshed in Power BI. Fabric deployment remains untested.
- Reviewed imports against package lists and runtime prerequisites. PySpark is installed by the streaming image, MLflow by the MLOps environment and Tesseract is a system prerequisite. DuckDB Spatial needs an initial extension download. Direct dependencies are pinned. Full transitive lockfiles and future network availability are outside the verification scope.
- Checked tracked files for common credential patterns, large artifacts and cache names. No matching credentials were found. This is a pattern-based check, not a security certification. Keep local caches and uploaded inputs private.
- Checked relative Markdown paths, guide availability, source attribution and external references. Of 25 distinct external targets outside this account, 24 returned HTTP 200. The MovieLens article DOI redirected to ACM, which denied the automated request. Crossref confirmed the title and DOI. No broken internal document links were found.

## Docker training and live API checks

The four scoring images below keep the application code root-owned. The service runs as `analyst` (UID 1000) with write access to the cache and report under `/app`. The Linux jobs checked that the cache and report started empty, verified the application code was read-only to the service, and ran the default startup command. Each container downloaded and checksum-verified its dataset, trained a fresh model, wrote the report and model as `analyst`, and started FastAPI.

| Container evidence | Dataset checks | HTTP checks | In-container suite |
|---|---|---|---|
| [Fraud](https://github.com/Karanaldo-07/banking-fraud-intelligence/actions/runs/52492156826/job/162392738051) | 284,807 transactions and reconciled splits | Single and batch scoring, average precision 0.677 on the generated report | 5 passed |
| [Credit](https://github.com/Karanaldo-07/explainable-credit-risk/actions/runs/52492171269/job/162392787220) | 30,000 accounts and 6,000 holdout records | Single prediction with six feature effects, report ROC AUC 0.790 | 5 passed |
| [Appointments](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/actions/runs/52492182370/job/162392823419) | 110,522 validated records and 26,451 holdout visits. Downloaded archive removed after fitting | Individual and batch risk estimates agreed. Average precision 0.278 and Brier loss 0.141 | 5 passed |
| [Movie recommendations](https://github.com/Karanaldo-07/hybrid-recommendation-engine/actions/runs/52492197857/job/162392873485) | 100,000 MovieLens ratings and 1,616 training films. Archive checksum rechecked | Personalized, cold-start, filtered and batch rankings. Hybrid NDCG@10 of 0.171 on 93 returning viewers | 7 passed |

All four HTTP checks fetched the dashboard, Plotly JavaScript and report, and confirmed invalid inputs returned 422. The container runs repeat tests already included in the 82-test portfolio total. Cold startup requires network access.

### Streaming and model serving

- [Streaming integration](https://github.com/Karanaldo-07/real-time-streaming-analytics/actions/runs/52492209937/job/162392914168) ran five tests in an isolated worker image, then exercised Kafka, PySpark and PostgreSQL with replay. The dashboard reported 900 accepted, nine duplicate, nine invalid and nine late events across 18 windows.
- [MLOps staging](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/actions/runs/52492223604/job/162393552352) trained the model, checked the live health, batch, prediction, report and monitoring endpoints against the rolled-back version, then ran six tests in the serving container.

## Distinct scope

The [earlier Pulse pipeline](https://github.com/Karanaldo-07/pulse-telemetry-pipeline) polls environmental feeds. Project 11 manages ordered messages and replay. The [e-commerce analysis](https://github.com/Karanaldo-07/ecommerce-customer-intelligence) and [retail warehouse](https://github.com/Karanaldo-07/retail-churn-fabric-analytics) examine customers and orders. Project 12 reprices historic meter readings by service date. The [bearing classifier](https://github.com/Karanaldo-07/ball-bearing-defect-detection) uses images. Project 13 estimates life from time series. The metro project adds projected spatial joins and directional journeys. The release project adds versioned monitoring, feedback and rollback.

The other projects separate alert triage, demand forecasting, probability calibration, hiring analysis, experiments, attendance planning, language classification, document extraction, query verification and personalized ranking. Shared libraries and dashboards do not change those distinct targets.

## Recommended six profile pins

These recommendations balance visual clarity, technical depth and the ability to demonstrate a complete workflow in an entry-level interview. No profile settings were changed.

1. [India Technology Hiring and Salary Coverage](https://github.com/Karanaldo-07/job-market-intelligence) — An immediately legible Power BI report for analyst and BI roles. Demonstrate a Pune filter and explain why sparse salary data limits a claim.
2. [Bengaluru Metro Demand and Station Access](https://github.com/Karanaldo-07/urban-mobility-intelligence) — A recognizable Indian transit map makes spatial joins and demand analysis easy to demonstrate. Explain why a radius cannot measure walking time.
3. [Airport Baggage Flow and Delay Monitoring](https://github.com/Karanaldo-07/real-time-streaming-analytics) — An operations dashboard backed by a real Compose recovery check. Show how independent offsets and event IDs prevent double counts.
4. [Utility Metering Lakehouse and Tariff History](https://github.com/Karanaldo-07/enterprise-data-lakehouse) — A settlement dashboard connects practical dbt and SQL work to historical tariffs. Walk through one corrected invoice input.
5. [Spreadsheet Analysis with Verified SQL Agents](https://github.com/Karanaldo-07/multi-agent-data-analyst) — A visible execution trace gives junior AI and Python candidates a concrete way to explain query restrictions and answer verification.
6. [Model Release and Drift Monitoring for Digit Recognition](https://github.com/Karanaldo-07/mlops-model-monitoring-platform) — The release dashboard ties ML metrics to engineering decisions. Demonstrate drift, rejection, deployment and rollback with reproducible evidence.
