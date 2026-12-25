# Nexora Analytics - Phase 1 Data Quality Report

## 1. Overview

Phase 1 established the data engineering foundation for Nexora Analytics using the Brazilian E-Commerce Public Dataset by Olist.

The nine source datasets were profiled, validated, and loaded into PostgreSQL staging tables.

## 2. Dataset Inventory

| Dataset | Rows | Columns |
|---|---:|---:|
| Customers | 99,441 | 5 |
| Orders | 99,441 | 8 |
| Order Items | 112,650 | 7 |
| Payments | 103,886 | 5 |
| Reviews | 99,224 | 7 |
| Products | 32,951 | 9 |
| Sellers | 3,095 | 4 |
| Geolocation | 1,000,163 | 5 |
| Category Translation | 71 | 2 |
| **Total** | **1,560,922** | - |

## 3. Data Quality Findings

- Total missing cells: 153,259.
- Exact duplicate geolocation rows: 261,831.
- No duplicate rows were found in the other eight datasets.
- Missing review comments are treated as optional fields.
- Missing order timestamps are preserved rather than automatically discarded.
- Missing product metadata is retained for downstream handling.

## 4. Orders Data Quality

The orders dataset contains 99,441 records.

Key findings:
- Delivered orders: 96,478.
- Average actual delivery time: 12.56 days.
- Average estimated delivery time: 23.74 days.
- Late deliveries: 7,826.
- On-time or early deliveries: 88,644.
- Late delivery percentage among delivered orders: 8.11%.

Additional timestamp anomalies were identified, including approval timestamps occurring after carrier timestamps. These records are retained for investigation rather than silently deleted.

## 5. PostgreSQL Staging Layer

All nine datasets were successfully loaded into PostgreSQL staging tables.

| Validation | Result |
|---|---|
| Total staging records | 1,560,922 |
| Staging tables | 9 |
| Primary-key and NOT NULL constraints | Verified |
| Additional analytical indexes | 8 |
| Total indexes | 17 |
| Orphan records across six audited relationships | 0 |

The staging layer intentionally does not enforce foreign-key constraints. Referential integrity was checked through separate validation queries.

## 6. Processing and Validation

The project includes reusable Python modules for:
- CSV loading.
- Required-column and missing-value validation.
- Column-name normalization.
- Datetime conversion.
- Dataset profiling.
- PostgreSQL connectivity and data loading.

An orders processing output was generated with delivery-time and late-delivery features.

## 7. Important Limitations

- The dataset represents historical Brazilian e-commerce activity, not live transactions.
- Missing values and timestamp anomalies require careful treatment.
- Repeated geolocation records are not automatically equivalent to invalid records; exact duplicates were identified separately.
- Observational data alone does not establish causal relationships.

## 8. Phase 1 Outcome

Phase 1 established the raw data ingestion, profiling, validation, and PostgreSQL staging foundation required for downstream customer analytics, experimentation, causal inference, and predictive modelling.

Detailed profiling outputs are available in `reports/data_quality/`.
