# Karan Sampat Bise · AI and Data Science Portfolio

**15 projects** · **82 tests passed locally and in CI** · **15 successful project workflows**

I work on practical questions in data engineering, analytics and machine learning. Each project links a decision to its data, implementation and measured results. The applications run locally.

[Skills and evidence](SKILLS_MATRIX.md) · [Project selection for 14 roles](MASTER_RESUME_PROJECT_GUIDE.md) · [Verification report](PORTFOLIO_AUDIT.md) · [Batch 3](BATCH_3_PORTFOLIO.md)

## Start with a demonstration

| If you have a minute | What to inspect |
|---|---|
| [Recover a baggage stream](https://github.com/Karanaldo-07/real-time-streaming-analytics) | A second consumer group replays 927 messages without doubling the ledger. |
| [Map Bengaluru metro demand](https://github.com/Karanaldo-07/urban-mobility-intelligence) | Select Benniganahalli and compare evening demand with the full-day destination ranking. |
| [Review a model release](https://github.com/Karanaldo-07/mlops-model-monitoring-platform) | Follow a contrast change through detection, retraining, approval and a rollback test. |

## Explore by discipline

| Discipline | Project links |
|---|---|
| Data Analytics | [Hiring](https://github.com/Karanaldo-07/job-market-intelligence) · [Experiments](https://github.com/Karanaldo-07/marketing-experiment-intelligence) · [Appointments](https://github.com/Karanaldo-07/healthcare-appointment-intelligence) · [Metro](https://github.com/Karanaldo-07/urban-mobility-intelligence) |
| Business Intelligence | [Hiring](https://github.com/Karanaldo-07/job-market-intelligence) · [Demand](https://github.com/Karanaldo-07/supply-chain-demand-intelligence) · [Lakehouse](https://github.com/Karanaldo-07/enterprise-data-lakehouse) |
| Data Science | [Credit](https://github.com/Karanaldo-07/explainable-credit-risk) · [Experiments](https://github.com/Karanaldo-07/marketing-experiment-intelligence) · [Appointments](https://github.com/Karanaldo-07/healthcare-appointment-intelligence) · [Engine life](https://github.com/Karanaldo-07/industrial-predictive-maintenance) |
| Artificial Intelligence | [Documents](https://github.com/Karanaldo-07/intelligent-document-processing) · [Analyst](https://github.com/Karanaldo-07/multi-agent-data-analyst) · [Feedback](https://github.com/Karanaldo-07/customer-feedback-intelligence) |
| Machine Learning | [Fraud](https://github.com/Karanaldo-07/banking-fraud-intelligence) · [Demand](https://github.com/Karanaldo-07/supply-chain-demand-intelligence) · [Credit](https://github.com/Karanaldo-07/explainable-credit-risk) · [Appointments](https://github.com/Karanaldo-07/healthcare-appointment-intelligence) · [Movies](https://github.com/Karanaldo-07/hybrid-recommendation-engine) · [Engine life](https://github.com/Karanaldo-07/industrial-predictive-maintenance) |
| Generative AI · earlier project | [VeriRAG](https://github.com/Karanaldo-07/evaluated-rag-assistant) |
| NLP | [Feedback](https://github.com/Karanaldo-07/customer-feedback-intelligence) · [Analyst](https://github.com/Karanaldo-07/multi-agent-data-analyst) |
| Data Engineering | [Streaming](https://github.com/Karanaldo-07/real-time-streaming-analytics) · [Lakehouse](https://github.com/Karanaldo-07/enterprise-data-lakehouse) · [Metro](https://github.com/Karanaldo-07/urban-mobility-intelligence) |
| MLOps | [MLOps](https://github.com/Karanaldo-07/mlops-model-monitoring-platform) · [Streaming](https://github.com/Karanaldo-07/real-time-streaming-analytics) · [Movies](https://github.com/Karanaldo-07/hybrid-recommendation-engine) |

The 15 numbered entries below are personal projects. The earlier VeriRAG repository adds a generative AI example outside that count. The spreadsheet analyst uses a constrained graph and an optional encoder. AI tools supported development and documentation. These benchmarks describe local or disposable test environments.

## Project directory

| No. | Repository | Evidence at a glance |
|---:|---|---|
| 1 | [Card Fraud Detection and Alert Prioritization](https://github.com/Karanaldo-07/banking-fraud-intelligence) | 85.3% precision at 56.1% recall |
| 2 | [Weekly Product Demand Forecasting and Stock Planning](https://github.com/Karanaldo-07/supply-chain-demand-intelligence) | 12 rolling forecast origins |
| 3 | [Credit Default Modeling and Probability Calibration](https://github.com/Karanaldo-07/explainable-credit-risk) | 0.790 test ROC AUC |
| 4 | [India Technology Hiring and Salary Coverage](https://github.com/Karanaldo-07/job-market-intelligence) | 19,994 postings and Power BI |
| 5 | [Campaign Conversion Lift and Experiment Design](https://github.com/Karanaldo-07/marketing-experiment-intelligence) | 11.52 basis points difference |
| 6 | [Appointment No-Show Risk and Capacity Planning](https://github.com/Karanaldo-07/healthcare-appointment-intelligence) | 26,451 later visits |
| 7 | [Customer Review Sentiment and Complaint Analysis](https://github.com/Karanaldo-07/customer-feedback-intelligence) | 0.780 macro F1 for TF-IDF + logistic |
| 8 | [Invoice and Receipt Extraction with OCR Validation](https://github.com/Karanaldo-07/intelligent-document-processing) | 194/196 synthetic fields matched |
| 9 | [Spreadsheet Analysis with Verified SQL Agents](https://github.com/Karanaldo-07/multi-agent-data-analyst) | 14/14 development questions |
| 10 | [Personalized Movie Ranking and Recommendation Diversity](https://github.com/Karanaldo-07/hybrid-recommendation-engine) | 0.171 hybrid NDCG@10 |
| 11 | [Airport Baggage Flow and Delay Monitoring](https://github.com/Karanaldo-07/real-time-streaming-analytics) | 927 simulated messages and recovery |
| 12 | [Utility Metering Lakehouse and Tariff History](https://github.com/Karanaldo-07/enterprise-data-lakehouse) | 1,200 synthetic meter-days |
| 13 | [Turbofan Remaining Life and Inspection Planning](https://github.com/Karanaldo-07/industrial-predictive-maintenance) | 14.079 cycles MAE |
| 14 | [Bengaluru Metro Demand and Station Access](https://github.com/Karanaldo-07/urban-mobility-intelligence) | 83 matched station origins |
| 15 | [Model Release and Drift Monitoring for Digit Recognition](https://github.com/Karanaldo-07/mlops-model-monitoring-platform) | 99.0% shifted holdout accuracy after retraining |

## Project evidence and screenshots

Expand an entry for its architecture, results, constraints and interview materials. Screenshots come from running local applications.

<details>
<summary><strong>01 · Card Fraud Detection and Alert Prioritization</strong></summary>

A review team has limited capacity. This prototype ranks anonymized transactions and shows how many false alarms and missed frauds accompany each cutoff.

**Features** — Chronological transaction classification with precision–recall analysis, alert queue simulation and batch scoring.

**Tools** — Python 3.12, pandas, NumPy, FastAPI, Plotly, pytest, scikit-learn, class weighting, precision–recall analysis, joblib.

**Results** — Holdout average precision 0.677, precision 85.3%, recall 56.1% and F1 0.677. The 75 alerts include 64 true positives and 11 false positives. There were 50 misses and 92,073 true negatives.

**Scope** — Portfolio prototype only. Two days cannot establish stability. PCA obscures meaning and its upstream fit cannot be audited here. Median substitution shows sensitivity, not causation. No live banking use.

**Roles** — Data Scientist, ML Engineer, Python Developer.

![Card Fraud Detection and Alert Prioritization dashboard](screens/banking-fraud-intelligence/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/banking-fraud-intelligence) · [b47179a1](https://github.com/Karanaldo-07/banking-fraud-intelligence/commit/b47179a19f6687c309f6d58d1d6370f2789d91b1) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/banking-fraud-intelligence/actions/runs/52493498849) · [Résumé](https://github.com/Karanaldo-07/banking-fraud-intelligence/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/banking-fraud-intelligence/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/banking-fraud-intelligence/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>02 · Weekly Product Demand Forecasting and Stock Planning</strong></summary>

A buyer needs next-week orders by product, with a way to stress demand and service assumptions before placing an order.

**Features** — Rolling-origin forecasts for product demand with smoothing and tree benchmarks, error diagnostics and stock scenarios.

**Tools** — Python 3.12, pandas, NumPy, FastAPI, Plotly, pytest, scikit-learn, exponential smoothing, rolling-origin validation.

**Results** — Across 3,244 held-out product-weeks, selected trees had 2.496 units MAE and 28.27% WAPE. Last-week MAE was 2.871. Smoothing edged ahead at 2.481.

**Scope** — Sales may reflect supply limits. Service scenarios assume a one-week protection period, roughly normal unbiased residuals and stable variability. Twelve recent errors include validation weeks. These targets have no guaranteed coverage.

**Roles** — Data Scientist, Business Analyst, Data Analyst.

![Weekly Product Demand Forecasting and Stock Planning dashboard](screens/supply-chain-demand-intelligence/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/supply-chain-demand-intelligence) · [506729d8](https://github.com/Karanaldo-07/supply-chain-demand-intelligence/commit/506729d8edd4e8f862124a5ef0ab77722660b112) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/supply-chain-demand-intelligence/actions/runs/52492238099) · [Résumé](https://github.com/Karanaldo-07/supply-chain-demand-intelligence/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/supply-chain-demand-intelligence/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/supply-chain-demand-intelligence/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>03 · Credit Default Modeling and Probability Calibration</strong></summary>

A research dashboard checks whether estimated next-month default probabilities match observed outcomes and where errors differ between groups.

**Features** — Compare default models, calibration curves and subgroup errors on a historical credit cohort.

**Tools** — Python 3.12, pandas, NumPy, FastAPI, Plotly, pytest, DuckDB SQL, scikit-learn, cross-validation, Brier loss, calibration.

**Results** — Calibrated boosting reached 0.790 test ROC AUC, 0.577 average precision and 0.132 Brier loss. Precision, recall and F1 each measured 55.3% at an illustrative 30% cutoff.

**Scope** — Historical research only. Never use this for credit approvals. The random split measures within-cohort performance. Binary sex coding excludes other identities, proxy effects remain possible, and raw group gaps neither prove nor rule out discrimination.

**Roles** — Data Scientist, ML Engineer, Data Analyst.

![Credit Default Modeling and Probability Calibration dashboard](screens/explainable-credit-risk/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/explainable-credit-risk) · [94c144d6](https://github.com/Karanaldo-07/explainable-credit-risk/commit/94c144d6f35449c63499394819c36db13e49cead) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/explainable-credit-risk/actions/runs/52493526620) · [Résumé](https://github.com/Karanaldo-07/explainable-credit-risk/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/explainable-credit-risk/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/explainable-credit-risk/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>04 · India Technology Hiring and Salary Coverage</strong></summary>

Compare historical hiring signals across Indian technology hubs. Separate what employers mention from what the sample can reliably tell us about pay.

**Features** — Explore skill demand and pay disclosure across Indian cities with DuckDB, Power BI, DAX and Plotly.

**Tools** — Python 3.12, pandas, NumPy, FastAPI, Plotly, pytest, DuckDB, SQL CTEs, window functions, dimensional modeling, Power BI, Power Query, DAX.

**Results** — Of 19,994 Indian sample postings, 1,483 were in Pune. Pune had 215 Python, 151 SQL and 131 AWS mentions. Only 64 Pune postings disclosed pay.

**Scope** — Historical noncommercial sample only. Changing monthly coverage makes growth claims unsafe. Counts do not represent current vacancies. Exact tag matching misses synonyms. Missing pay is selective and source annualization is taken as supplied.

**Roles** — BI Analyst, SQL Developer, Data Engineer, Business Analyst.

![India Technology Hiring and Salary Coverage dashboard](screens/job-market-intelligence/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/job-market-intelligence) · [132e8433](https://github.com/Karanaldo-07/job-market-intelligence/commit/132e8433bcdb35e21554ea009633461c8038f633) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/job-market-intelligence/actions/runs/52492254812) · [Résumé](https://github.com/Karanaldo-07/job-market-intelligence/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/job-market-intelligence/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/job-market-intelligence/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>05 · Campaign Conversion Lift and Experiment Design</strong></summary>

A marketing team needs to know whether a measured conversion difference is precise enough to justify a new campaign test. This lab connects assignment-level analysis with sample planning and break-even costs.

**Features** — Estimate conversion differences, quantify uncertainty and plan sample sizes using the Criteo uplift benchmark.

**Tools** — Python 3.12, pandas, NumPy, FastAPI, Plotly, pytest, SciPy, two-proportion tests, confidence intervals, power analysis, Holm correction.

**Results** — Control converted at 0.1938% (4,063/2,096,937), treatment at 0.3089% (36,711/11,882,655). The difference was 11.52 basis points, 95% CI 10.85–12.19. Cohen’s h was 0.0232.

**Scope** — Criteo pooled several tests and subsampled nonuniformly for privacy. These estimates describe the released benchmark. The original campaign uplift and return cannot be recovered. Independence and allocation cannot be fully audited. Naive intervals ignore clustering and selection.

**Roles** — Data Scientist, Data Analyst, Business Analyst.

![Campaign Conversion Lift and Experiment Design dashboard](screens/marketing-experiment-intelligence/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/marketing-experiment-intelligence) · [dce66aeb](https://github.com/Karanaldo-07/marketing-experiment-intelligence/commit/dce66aebd251293c62f10977e0f2350fcca6c9eb) · 6 local tests · [CI passed](https://github.com/Karanaldo-07/marketing-experiment-intelligence/actions/runs/52492271220) · [Résumé](https://github.com/Karanaldo-07/marketing-experiment-intelligence/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/marketing-experiment-intelligence/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/marketing-experiment-intelligence/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>06 · Appointment No-Show Risk and Capacity Planning</strong></summary>

Estimate aggregate attendance and the size of an optional reminder queue from scheduling information. No personal health history enters the model.

**Features** — Retrospective scheduling analysis with calibrated risk estimates, reminder workload and subgroup checks.

**Tools** — Python, SQLite, pandas, scikit-learn, XGBoost, FastAPI, Plotly, isotonic regression, precision–recall analysis, joblib.

**Results** — On 26,451 held-out appointments the calibrated forest reached 0.278 average precision, 0.141 Brier loss, 28.1% precision and 66.7% recall. It flagged 3,254 misses and 8,343 attended visits.

**Scope** — Portfolio prototype without clinical validation. Never deny care or overbook from these estimates. Full-day comparisons include bookings added during that day. They are retrospective, not forecasts made before opening. Repeated patients and a short period limit independence. False positive rates were 39.6% for F and 36.9% for M. Binary recorded groups and omitted access barriers limit the audit.

**Roles** — Data Scientist, ML Engineer, Data Analyst.

![Appointment No-Show Risk and Capacity Planning dashboard](screens/healthcare-appointment-intelligence/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/healthcare-appointment-intelligence) · [ac03c6e7](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/commit/ac03c6e777db53b56fab5e421b31c24770edda32) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/actions/runs/52493560125) · [Résumé](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/healthcare-appointment-intelligence/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>07 · Customer Review Sentiment and Complaint Analysis</strong></summary>

Identify recurring product complaints, search for similar comments and compare text models on later reviews.

**Features** — Compare TF-IDF and MiniLM on later reviews, explore complaint themes and retrieve similar feedback.

**Tools** — Python, pandas, SQL, scikit-learn, ONNX Runtime, Hugging Face tokenizers, FastAPI, Plotly, MiniLM, TF-IDF, NMF, cosine search.

**Results** — Macro F1 on the same 1,000 reviews from 2012 — TF-IDF + NB 0.692, TF-IDF + logistic 0.780, MiniLM + logistic 0.717. MiniLM made 45 false positive and 167 false negative predictions.

**Scope** — Star ratings are weak labels. Review-level polarity does not validate aspect accuracy. Short strings, negation, sarcasm and indirect phrasing can defeat the rules. The 2012 sample is partial. The index searches training reviews only. Training data may contain names despite basic cleanup. Keep this local and never enter private feedback.

**Roles** — NLP Engineer, AI Engineer, Data Analyst.

![Customer Review Sentiment and Complaint Analysis dashboard](screens/customer-feedback-intelligence/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/customer-feedback-intelligence) · [7a7b6f63](https://github.com/Karanaldo-07/customer-feedback-intelligence/commit/7a7b6f63812577c4b421750774528ebf69108a28) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/customer-feedback-intelligence/actions/runs/52493669742) · [Résumé](https://github.com/Karanaldo-07/customer-feedback-intelligence/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/customer-feedback-intelligence/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/customer-feedback-intelligence/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>08 · Invoice and Receipt Extraction with OCR Validation</strong></summary>

Turn one-page scans into checkable fields, item rows and machine-readable exports. Reviewers can locate a value on the source page and investigate inconsistent totals.

**Features** — Extract fields and item rows from one-page scans, verify arithmetic and review OCR locations before export.

**Tools** — Python, OpenCV, Tesseract 5, SQLite, Pydantic, FastAPI, Plotly, ReportLab, pypdfium2, rule-based entity recognition, OCR validation.

**Results** — 194 of 196 field values matched exactly (98.98%). Initial testing on 16 fixtures found ten missing titles. After the heading fix, those 16 passed all fields. Twelve additional layouts yielded 82 of 84 correct fields.

**Scope** — Small template-based regression suite, with 16 examples used for development. It cannot measure real-world accuracy. English, one page, simple item names and decimal USD layouts only. Confidence is the minimum OCR token score on a line, not a calibrated probability. History is unencrypted and local. Avoid private files and network exposure.

**Roles** — AI Engineer, Python Developer, Data Engineer.

![Invoice and Receipt Extraction with OCR Validation dashboard](screens/intelligent-document-processing/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/intelligent-document-processing) · [7ec89156](https://github.com/Karanaldo-07/intelligent-document-processing/commit/7ec89156069e7b64a19353bb4216549e357007f4) · 6 local tests · [CI passed](https://github.com/Karanaldo-07/intelligent-document-processing/actions/runs/52492300176) · [Résumé](https://github.com/Karanaldo-07/intelligent-document-processing/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/intelligent-document-processing/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/intelligent-document-processing/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>09 · Spreadsheet Analysis with Verified SQL Agents</strong></summary>

Ask a constrained question about a spreadsheet and inspect the calculation, group totals and verification evidence before quoting an answer.

**Features** — A constrained LangGraph workflow translates aggregate questions into read-only DuckDB queries and checks results in pandas.

**Tools** — Python, LangGraph, DuckDB, pandas, FastAPI, Plotly, Pydantic, SQLGlot, ONNX Runtime, MiniLM, openpyxl.

**Results** — Matched 14 of 14 development questions, including ten grammar cases and four MiniLM paraphrases. The first run missed a transposed column name. The corrected plan reports its substitution.

**Scope** — Small in-design benchmark. The score cannot establish general question answering ability. One aggregate, at most one grouping and no row filters or joins. External LLM paths are absent. Generated explanations use templates. The three-second interrupt is a soft SQL limit, separate from parsing and inference. Intended for local use without hostile public traffic.

**Roles** — AI Engineer, Python Developer, Data Analyst.

![Spreadsheet Analysis with Verified SQL Agents dashboard](screens/multi-agent-data-analyst/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/multi-agent-data-analyst) · [c1ef985c](https://github.com/Karanaldo-07/multi-agent-data-analyst/commit/c1ef985c998f178728b72ac0c1d40f94c1c3bcfd) · 7 local tests · [CI passed](https://github.com/Karanaldo-07/multi-agent-data-analyst/actions/runs/52493603419) · [Résumé](https://github.com/Karanaldo-07/multi-agent-data-analyst/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/multi-agent-data-analyst/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/multi-agent-data-analyst/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>10 · Personalized Movie Ranking and Recommendation Diversity</strong></summary>

Which unseen films should a viewer explore first? Compare six ranking strategies, adjust preferences and inspect the contribution of each signal to each recommendation.

**Features** — Compare six recommenders on chronological MovieLens ratings and inspect cold starts, coverage and ranking trade-offs.

**Tools** — Python, NumPy, SciPy, pandas, scikit-learn, FastAPI, Plotly, cosine similarity, sparse matrices, matrix factorization, ranking metrics, pytest.

**Results** — Across 93 returning viewers, hybrid NDCG@10 was 0.171 versus 0.157 for popularity. Precision@10 was 0.146 versus 0.125.

**Scope** — Small returning cohort, historical rating timestamps and incomplete exposure labels. Training contains 244 films without any likes. New films are outside the benchmark. Unrated items may still be relevant. These offline scores cannot establish commercial impact.

**Roles** — Machine Learning Engineer, Data Scientist, Python Developer.

![Personalized Movie Ranking and Recommendation Diversity dashboard](screens/hybrid-recommendation-engine/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/hybrid-recommendation-engine) · [eec54634](https://github.com/Karanaldo-07/hybrid-recommendation-engine/commit/eec54634b613a1998e7545d19b36e538f4655cd0) · 7 local tests · [CI passed](https://github.com/Karanaldo-07/hybrid-recommendation-engine/actions/runs/52492197857) · [Résumé](https://github.com/Karanaldo-07/hybrid-recommendation-engine/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/hybrid-recommendation-engine/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/hybrid-recommendation-engine/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>11 · Airport Baggage Flow and Delay Monitoring</strong></summary>

A baggage team needs to locate slow conveyors without counting scanner retries as additional bags.

**Features** — Process simulated baggage scans with Kafka, PySpark and PostgreSQL. Track late events, duplicates and belt delays across replayable windows.

**Tools** — Python, Kafka, PySpark, PostgreSQL, SQLite, Docker Compose, FastAPI, Plotly.

**Results** — 927 simulated messages produced 900 accepted scans, nine duplicates, nine invalid records and nine late arrivals. Replaying all offsets left 18 windows unchanged.

**Scope** — Simulated inputs, no production throughput estimate. Spark runs in local mode within the worker. A crash after publishing an exception may repeat its Kafka key. The broker is single-node and the isolated Compose network uses trust authentication. Never expose it. IDs and timestamps cover one fixture day.

**Roles** — Data Engineer, SQL Developer.

![Airport Baggage Flow and Delay Monitoring dashboard](screens/real-time-streaming-analytics/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/real-time-streaming-analytics) · [24ed3d62](https://github.com/Karanaldo-07/real-time-streaming-analytics/commit/24ed3d62e754c29a72a0c6c1b648a0138fd08ef6) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/real-time-streaming-analytics/actions/runs/52492209937) · [Résumé](https://github.com/Karanaldo-07/real-time-streaming-analytics/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/real-time-streaming-analytics/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/real-time-streaming-analytics/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>12 · Utility Metering Lakehouse and Tariff History</strong></summary>

A utility analyst must explain why charges changed when meters were corrected after a price revision.

**Features** — Reconcile meter corrections with historical electricity tariffs using incremental ingestion, Parquet, DuckDB and tested dbt models.

**Tools** — Python, SQLite, HTTP, JSON, CSV, DuckDB, Parquet, dbt Core, SQL, Plotly, FastAPI.

**Results** — Two batches produced 1,200 meter-days, 22,382 kWh and 223,832 simulated cents. Replaying both inputs reproduced the identical report.

**Scope** — Synthetic, single-writer demonstration. Batches must arrive in order. No deletion feed, retroactive price amendments or changing meter zones. Silver and Gold commit separately. Fabric and Power BI execution remain unverified.

**Roles** — Data Engineer, BI Developer, SQL Developer.

![Utility Metering Lakehouse and Tariff History dashboard](screens/enterprise-data-lakehouse/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/enterprise-data-lakehouse) · [37927777](https://github.com/Karanaldo-07/enterprise-data-lakehouse/commit/3792777721756e2a362bd775aef514bf11f4634d) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/enterprise-data-lakehouse/actions/runs/52492327495) · [Résumé](https://github.com/Karanaldo-07/enterprise-data-lakehouse/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/enterprise-data-lakehouse/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/enterprise-data-lakehouse/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>13 · Turbofan Remaining Life and Inspection Planning</strong></summary>

Which simulated engines would enter an inspection queue first, and how often does a simple warning rule miss a short remaining life?

**Features** — Estimate remaining cycles from operating histories, benchmark unseen engines and simulate early warnings using NASA C-MAPSS FD001.

**Tools** — Python, NumPy, pandas, scikit-learn, histogram gradient boosting, Ridge, joblib, FastAPI, Plotly.

**Results** — On 100 unseen test engines, boosting achieved 14.079 cycles MAE and 19.158 cycles RMSE. The median baseline had 39.080 cycles MAE.

**Scope** — For education only. Never use for real inspections or aircraft decisions. The simulator covers one FD001 regime. Fitting targets and predictions are capped at 125, below 11 true endpoint labels. Feature substitution can produce implausible inputs. Priority is an ordering rule, not a calibrated failure probability.

**Roles** — Machine Learning Engineer, Data Scientist.

![Turbofan Remaining Life and Inspection Planning dashboard](screens/industrial-predictive-maintenance/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/industrial-predictive-maintenance) · [6e4d5565](https://github.com/Karanaldo-07/industrial-predictive-maintenance/commit/6e4d5565faa6babf6888fdb91a94772130054863) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/industrial-predictive-maintenance/actions/runs/52493633948) · [Résumé](https://github.com/Karanaldo-07/industrial-predictive-maintenance/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/industrial-predictive-maintenance/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/industrial-predictive-maintenance/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>14 · Bengaluru Metro Demand and Station Access</strong></summary>

Which stations concentrate departures, where are the busiest directional pairs and which catchments have little overlap with the rest of the system?

**Features** — Map hourly metro journeys, directional demand and station catchment overlap in Bengaluru using spatial SQL and projected coordinates.

**Tools** — Python, DuckDB Spatial, spatial SQL, Parquet, pandas, pyproj, Shapely, scikit-learn DBSCAN, FastAPI, Plotly.

**Results** — Across 1–18 August 2025 the feed recorded 12,059,475 journeys. The 19:00 hour accounted for 1,115,761. The union of 800 m station buffers measured 128.9 km².

**Scope** — The unofficial GTFS version is dated 5 December 2026, later than the observation period. Station points and straight segments lack surveyed accuracy. Buffers ignore barriers, service availability, entrances and population. No walking times, actual paths, train loads, live traffic or citywide mode share can be inferred.

**Roles** — Data Analyst, Geospatial Analyst.

![Bengaluru Metro Demand and Station Access dashboard](screens/urban-mobility-intelligence/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/urban-mobility-intelligence) · [f8e42db7](https://github.com/Karanaldo-07/urban-mobility-intelligence/commit/f8e42db7c40a4ef8a54ef874decfa303a57d0ba3) · 5 local tests · [CI passed](https://github.com/Karanaldo-07/urban-mobility-intelligence/actions/runs/52492450646) · [Résumé](https://github.com/Karanaldo-07/urban-mobility-intelligence/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/urban-mobility-intelligence/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/urban-mobility-intelligence/blob/main/LEARNING_GUIDE.md)

</details>

<details>
<summary><strong>15 · Model Release and Drift Monitoring for Digit Recognition</strong></summary>

When scanner contrast changes, can an operator detect degraded digit classifications, evaluate a replacement and reverse the release?

**Features** — Track digit classifiers in MLflow, detect simulated input and prediction drift, approve version changes and verify FastAPI rollback.

**Tools** — Python, scikit-learn, MLflow Tracking and Model Registry, SQLite, FastAPI, Docker, GitHub Actions, Plotly.

**Results** — On 300 separate holdout images, shifted accuracy was 83.7% for the baseline and 99.0% for the approved challenger. Clean accuracy changed from 99.3% to 99.0%. The rollback probe matched.

**Scope** — Local policy approval with one writer. The rollback deliberately restores the weaker model. The demonstration uses a known artificial perturbation with immediate simulated label delivery and no writer-level split. It cannot establish resilience to other scanners or unseen writers. Use only trusted local artifacts. No authentication or commercial hosting.

**Roles** — MLOps Engineer, ML Engineer, Python Developer.

![Model Release and Drift Monitoring for Digit Recognition dashboard](screens/mlops-model-monitoring-platform/dashboard.png)

[Open repository](https://github.com/Karanaldo-07/mlops-model-monitoring-platform) · [314611d7](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/commit/314611d7526107bc3eed1ac6b99095f005bf5df9) · 6 local tests · [CI passed](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/actions/runs/52492223604) · [Résumé](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/blob/main/RESUME_GUIDE.md) · [Interview](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/blob/main/INTERVIEW_GUIDE.md) · [Learning](https://github.com/Karanaldo-07/mlops-model-monitoring-platform/blob/main/LEARNING_GUIDE.md)

</details>

## Reproduce a result

Open the repository, follow its README in an isolated environment, run the pipeline and tests, and compare report.json with the published snapshot. Time measurements vary by machine. The 15 repositories contain 340 interview questions and answers across their individual guides.

## Attribution

Original project code uses the license in each repository. Datasets, trained artifacts, screenshots and third-party material retain applicable terms. Inspect each README before reuse. The Bengaluru map uses BMRCL ridership and Vivek Matthew’s [station data](https://github.com/Vonter/bmrcl-gtfs) derived from © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) under [ODbL](https://opendatacommons.org/licenses/odbl/1-0/). [Derived database and methods](https://github.com/Karanaldo-07/urban-mobility-intelligence). Appointment aggregates retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Movie recommendations acknowledge GroupLens at the University of Minnesota and [Harper and Konstan](https://doi.org/10.1145/2827872).
