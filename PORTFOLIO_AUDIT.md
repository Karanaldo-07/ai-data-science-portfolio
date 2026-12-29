# Portfolio verification report

[Directory](README.md) · [Role guide](MASTER_RESUME_PROJECT_GUIDE.md) · [Skills](SKILLS_MATRIX.md)

This audit covers the exact 15 revisions below. Each repository was public and had a description, topics, an architecture diagram, a rendered README with a running application screenshot, a license, an evaluation report and three preparation guides. The screenshot files in this index matched the public repository bytes. The local column counts tests run with warnings treated as errors. Hosted counts cover the standard test job. Docker repeats are listed separately. The linked Actions runs passed at the recorded revisions.

| Project | Revision | Local | Hosted | Interpretation |
|---|---|---:|---|---|
| 1. [Fraud](https://github.com/Karanaldo-07/banking-fraud-intelligence) | [b47179a1](https://github.com/Karanaldo-07/banking-fraud-intelligence/commit/b47179a19f6687c309f6d58d1d6370f2789d91b1) | 5 | [5 passed](https://github.com/Karanaldo-07/banking-fraud-intelligence/actions/runs/52493498849) | Rare-event queue. Two days of anonymized transactions limit generalization. |
| 2. [Demand](https://github.com/Karanaldo-07/supply-chain-demand-intelligence) | [506729d8](https://github.com/Karanaldo-07/supply-chain-demand-intelligence/commit/506729d8edd4e8f862124a5ef0ab77722660b112) | 5 | [5 passed](https://github.com/Karanaldo-07/supply-chain-demand-intelligence/actions/runs/52492238099) | Weekly forecasts. Smoothing had lower holdout MAE than the selected trees. |
| 3. [Credit](https://github.com/Karanaldo-07/explainable-credit-risk) | [94c144d6](https://github.com/Karanaldo-07/explainable-credit-risk/commit/94c144d6f35449c63499394819c36db13e49cead) | 5 | [5 passed](https://github.com/Karanaldo-07/explainable-credit-risk/actions/runs/52493526620) | Calibration analysis. Historical cohort only. No credit approval use. |
| 4. [Hiring](https://github.com/Karanaldo-07/job-market-intelligence) | [132e8433](https://github.com/Karanaldo-07/job-market-intelligence/commit/132e8433bcdb35e21554ea009633461c8038f633) | 5 | [5 passed](https://github.com/Karanaldo-07/job-market-intelligence/actions/runs/52492254812) | Power BI Desktop checks and DuckDB totals. Regional salary coverage is selective. |
| 5. [Experiments](https://github.com/Karanaldo-07/marketing-experiment-intelligence) | [dce66aeb](https://github.com/Karanaldo-07/marketing-experiment-intelligence/commit/dce66aebd251293c62f10977e0f2350fcca6c9eb) | 6 | [6 passed](https://github.com/Karanaldo-07/marketing-experiment-intelligence/actions/runs/52492271220) | Benchmark inference. Sampled campaign data cannot establish original financial impact. |
| 6. [Appointments](https://github.com/Karanaldo-07/healthcare-appointment-intelligence) | [ac03c6e7](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/commit/ac03c6e777db53b56fab5e421b31c24770edda32) | 5 | [5 passed](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/actions/runs/52493560125) | Attendance risk only. No clinical validation. The full-day view is retrospective. |
| 7. [Feedback](https://github.com/Karanaldo-07/customer-feedback-intelligence) | [7a7b6f63](https://github.com/Karanaldo-07/customer-feedback-intelligence/commit/7a7b6f63812577c4b421750774528ebf69108a28) | 5 | [5 passed](https://github.com/Karanaldo-07/customer-feedback-intelligence/actions/runs/52493669742) | 1,000 later reviews. Stars are weak labels. TF-IDF outperformed the frozen encoder. |
| 8. [Documents](https://github.com/Karanaldo-07/intelligent-document-processing) | [7ec89156](https://github.com/Karanaldo-07/intelligent-document-processing/commit/7ec89156069e7b64a19353bb4216549e357007f4) | 6 | [6 passed](https://github.com/Karanaldo-07/intelligent-document-processing/actions/runs/52492300176) | Synthetic OCR suite. Twelve additional layouts yielded 82 of 84 correct fields. |
| 9. [Analyst](https://github.com/Karanaldo-07/multi-agent-data-analyst) | [c1ef985c](https://github.com/Karanaldo-07/multi-agent-data-analyst/commit/c1ef985c998f178728b72ac0c1d40f94c1c3bcfd) | 7 | [7 passed](https://github.com/Karanaldo-07/multi-agent-data-analyst/actions/runs/52493603419) | Constrained LangGraph workflow. Four encoder cases and ten grammar cases. No generative agent claim. |
| 10. [Movies](https://github.com/Karanaldo-07/hybrid-recommendation-engine) | [eec54634](https://github.com/Karanaldo-07/hybrid-recommendation-engine/commit/eec54634b613a1998e7545d19b36e538f4655cd0) | 7 | [7 passed](https://github.com/Karanaldo-07/hybrid-recommendation-engine/actions/runs/52492197857) | 93 returning viewers. Coverage rose while genre diversity fell. |
| 11. [Streaming](https://github.com/Karanaldo-07/real-time-streaming-analytics) | [24ed3d62](https://github.com/Karanaldo-07/real-time-streaming-analytics/commit/24ed3d62e754c29a72a0c6c1b648a0138fd08ef6) | 5 | [5 passed](https://github.com/Karanaldo-07/real-time-streaming-analytics/actions/runs/52492209937) | Compose verified Kafka, Spark windows, PostgreSQL, dead letters, replay and dashboard. Input is simulated. |
| 12. [Lakehouse](https://github.com/Karanaldo-07/enterprise-data-lakehouse) | [37927777](https://github.com/Karanaldo-07/enterprise-data-lakehouse/commit/3792777721756e2a362bd775aef514bf11f4634d) | 5 | [5 passed](https://github.com/Karanaldo-07/enterprise-data-lakehouse/actions/runs/52492327495) | dbt rebuilt five models with three data tests per batch. Fabric is a migration plan only. |
| 13. [Engine life](https://github.com/Karanaldo-07/industrial-predictive-maintenance) | [6e4d5565](https://github.com/Karanaldo-07/industrial-predictive-maintenance/commit/6e4d5565faa6babf6888fdb91a94772130054863) | 5 | [5 passed](https://github.com/Karanaldo-07/industrial-predictive-maintenance/actions/runs/52493633948) | 100 separate simulated test engines. The warning rule missed seven short-life cases. |
| 14. [Metro](https://github.com/Karanaldo-07/urban-mobility-intelligence) | [f8e42db7](https://github.com/Karanaldo-07/urban-mobility-intelligence/commit/f8e42db7c40a4ef8a54ef874decfa303a57d0ba3) | 5 | [5 passed](https://github.com/Karanaldo-07/urban-mobility-intelligence/actions/runs/52492450646) | 18 observation days. Geography comes from a later snapshot. No live service inference. |
| 15. [MLOps](https://github.com/Karanaldo-07/mlops-model-monitoring-platform) | [314611d7](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/commit/314611d7526107bc3eed1ac6b99095f005bf5df9) | 6 | [6 passed](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/actions/runs/52492223604) | Two model releases in MLflow. The artificial shift is known. Staging is disposable. |

## Hosted model and encoder tests

**82 passed, zero skipped across 15 standard jobs.** The six revised jobs ran 32 tests. The other nine projects retained their verified runs at unchanged commits. The three revised projects with Dockerfiles also repeated 15 tests in freshly built images. The remaining three Docker jobs were rechecked at their existing revisions.

Each revised workflow runs the pipeline in a fresh checkout, checks that the required files exist and are nonempty, and runs pytest. It reads the JUnit XML report and fails if any test skips or the named case is missing. Only pip dependencies are cached. The workflows do not upload model files or datasets as artifacts.

| Test job | What the pipeline prepares | Previously skipped test |
|---|---|---|
| [Fraud](https://github.com/Karanaldo-07/banking-fraud-intelligence/actions/runs/52493498849/job/162397293467) | Card fraud classifier for individual and batch scoring | `test_batch` |
| [Credit](https://github.com/Karanaldo-07/explainable-credit-risk/actions/runs/52493526620/job/162397389566) | Calibrated classifier and feature medians | `test_score` |
| [Appointments](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/actions/runs/52493560125/job/162397504413) | Fitted attendance risk model | `test_batch` |
| [Feedback](https://github.com/Karanaldo-07/customer-feedback-intelligence/actions/runs/52493669742/job/162397880334) | Verified MiniLM weights, classifiers, topics and search vectors | `test_embeddings` |
| [Analyst](https://github.com/Karanaldo-07/multi-agent-data-analyst/actions/runs/52493603419/job/162397653607) | Checksum-verified pretrained MiniLM encoder and tokenizer for four semantic queries | `test_semantic` |
| [Engine life](https://github.com/Karanaldo-07/industrial-predictive-maintenance/actions/runs/52493633948/job/162397758766) | NASA FD001 data and fitted regressor for forecast reproduction | `test_reproduction` |

The pipelines require access to their public sources. An unavailable download or mismatched checksum fails the job. Local users can still run a subset without training. To reproduce full coverage, run `python pipeline.py` before `python -m pytest -q -rs` in each project environment.

## FastAPI TestClient verification

A strict import reproduced the Starlette warning in 13 of 15 local environments. Customer feedback and the data analyst already had httpx2 installed. All 15 projects now declare `httpx2==2.18.4` directly. Each `pytest.ini` makes `StarletteDeprecationWarning` an error. The fraud suite failed at collection under that rule before the new dependency was installed.

- **Local** — All 82 tests passed without skips or warnings using `python -m pytest -q -W error -p no:cacheprovider`. Each environment passed dependency checks and imported TestClient with the httpx2 backend.
- **Fresh local runs** — The six revised projects also passed all 32 tests with warnings treated as errors after downloading inputs into empty caches. Their CI report checks rejected both a skipped case and an absent case in local negative tests.
- **Docker** — Six Linux jobs repeated 33 tests inside the images. All passed. No TestClient deprecation appeared in any of the 21 hosted job logs. Docker was unavailable on the local Windows host.

## Verification boundaries

- Earlier browser checks covered desktop interaction and narrow layouts. This dependency update did not repeat the browser checks.
- The newer streaming and MLOps workflows ran live disposable containers. No commercial service was deployed. The Power BI report in Hiring was refreshed during Batch 1. The later utility model definition was checked against DuckDB column names. It was not refreshed in Power BI. Fabric deployment remains untested.
- Reviewed imports against package lists and runtime prerequisites. PySpark is installed by the streaming image, MLflow by the MLOps environment and Tesseract is a system prerequisite. DuckDB Spatial needs an initial extension download. Direct dependencies are pinned. Full transitive lockfiles and future network availability are outside the verification scope.
- Checked tracked files for common credential patterns, large artifacts and cache names. No matching credentials were found. This is a pattern-based check, not a security certification. Keep local caches and uploaded inputs private.
- Checked relative Markdown paths, guide availability, source attribution and external references. Of 25 distinct external targets outside this account, 24 returned HTTP 200. The MovieLens article DOI redirected to ACM, which denied the automated request. Crossref confirmed the title and DOI. No broken internal document links were found.

## Docker training and live API checks

The four scoring images below keep the application code root-owned. The service runs as `analyst` (UID 1000) with write access to the cache and report under `/app`. The Linux jobs checked that the cache and report started empty, verified the application code was read-only to the service, and ran the default startup command. Each container downloaded and checksum-verified its dataset, trained a fresh model, wrote the report and model as `analyst`, and started FastAPI.

| Container evidence | Dataset checks | HTTP checks | In-container suite |
|---|---|---|---|
| [Fraud](https://github.com/Karanaldo-07/banking-fraud-intelligence/actions/runs/52493498849/job/162397294138) | 284,807 transactions and reconciled splits | Single and batch scoring, average precision 0.677 on the generated report | 5 passed |
| [Credit](https://github.com/Karanaldo-07/explainable-credit-risk/actions/runs/52493526620/job/162397389020) | 30,000 accounts and 6,000 holdout records | Single prediction with six feature effects, report ROC AUC 0.790 | 5 passed |
| [Appointments](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/actions/runs/52493560125/job/162397504813) | 110,522 validated records and 26,451 holdout visits. Downloaded archive removed after fitting | Individual and batch risk estimates agreed. Average precision 0.278 and Brier loss 0.141 | 5 passed |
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
