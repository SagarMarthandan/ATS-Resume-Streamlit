Sagar Marthandan — Data Engineering Portfolio

Data Analytics Engineering aspirant based in Kiel, Germany, with 4+ years of professional experience in data infrastructure and systems
programming at IBM. Hands-on project experience building ELT pipelines on Snowflake, dbt, and Airflow — covering CI/CD, data
governance, RBAC, and data lineage. Currently building working knowledge in LLMs, Retrieval-Augmented Generation (RAG), and
LangGraph systems. M.Sc. in Computer Science from CAU Kiel; full project portfolio at github.com/SagarMarthandan. German B1 in
progress

🗂 Projects Index

#

1

2

3

4

5

6

7

8

Project

Core Stack

🏁 F1 Ingestion — Azure ELT Platform

Azure · Databricks · ADF · Delta Lake

📺 YouTube E2E Data Pipeline

🏠 Airbnb dbt + Snowflake + Dagster

🌦 Weather Data Analytics Pipeline

Airflow · PostgreSQL · Docker · Soda · GitHub
Actions

dbt · Snowflake · Dagster · SCD Type 2

Airflow · dbt · PostgreSQL · Superset · Docker

₿ BTC Whale Alerts — dbt + Snowflake

dbt · Snowflake · Looker Studio · CI/CD

🏎 Ergast F1 — Databricks Medallion

🏦 Kafka FX Rates Pipeline

📊 COMAD PCA — Robust Dimensionality
Reduction

Azure Databricks · Delta Lake · Unity Catalog ·
PySpark

Apache Kafka · Python · Pandas · Jupyter

Python · NumPy · Scikit-Learn · Jupyter

🚲 Bike Rentals — dbt + Snowflake
9
10 📈 Adventure Works — Power BI Dashboard

dbt · Snowflake · Jinja Macros

Power BI · DAX · M-Code

11

🗄 SQL Practice & Revision

MySQL · Window Functions · Joins

Complexity

⭐⭐⭐⭐⭐

⭐⭐⭐⭐⭐

⭐⭐⭐⭐⭐

⭐⭐⭐⭐

⭐⭐⭐⭐

⭐⭐⭐⭐

⭐⭐⭐

⭐⭐⭐

⭐⭐

⭐⭐

⭐

1. 🏁 F1 Ingestion — Azure ELT Platform

An end-to-end Formula 1 ELT platform built on Azure, ingesting Ergast F1 datasets (CSV/JSON), orchestrated by Azure Data
Factory, and transformed through the Medallion Architecture using Databricks & Delta Lake.

🏗 Architecture

Ergast F1 Data (CSV/JSON

Azure Data Factory Pipeline

Databricks — Medallion
Architecture
ADLS Gen2 (raw/

🥉 Bronze: Raw Delta
Tables

🥈 Silver: Cleansed &
Schema-Enforced

🥇 Gold: Aggregated /
Business-Ready

Analysis Notebooks

✨ Key Highlights

Cloud-Native ELT: Built a cloud-native  ELT  platform on  Azure  ingesting  Ergast Formula 1   CSV / JSON  datasets into  ADLS Gen2
via  Azure Data Factory  pipelines

Medallion Architecture: Implemented the full  Medallion Architecture  ( Bronze  →  Silver  →  Gold ) on  Azure Databricks
with  Delta Lake  for  ACID -compliant, incremental data processing

Secure Governance: Secured all credentials using  Azure Key Vault  with  Service Principal  authentication, and documented
SAS token  and  access key  mounting patterns

PySpark Engineering: Engineered  PySpark  transformations in the  Silver  layer including schema enforcement, type casting, and
column standardisation from  CamelCase  to  snake_case

Analytical Delivery: Delivered a  Gold  analytics layer with driver standings, race results aggregations, and dominant driver metrics,
consumed via  Databricks  analysis notebooks

🛠 Tech Stack

Category

Tools

Description

Cloud
Platform

Processing

Azure  Azure (Resource Group, ADLS Gen2, Key
Azure
Vault)

Host for data lake, secrets, and compute resources

Databricks  Azure Databricks,
Databricks

Apache Spark
Apache Spark

PySpark, Spark SQL

Compute engine for Medallion Architecture
transformations

Orchestration

Azure Data Factory  Azure Data Factory
Azure Data Factory

Storage
Format

Languages

Delta Lake  Delta Lake, Parquet
Delta Lake

Python  Python,  SQLSQL  SQL
Python

Managed ETL service for pipeline scheduling and
notebook triggering

High-performance storage with ACID transactions and
schema enforcement

Primary languages for data engineering and analytical
queries

2. 📺 YouTube E2E Data Pipeline

A containerized ELT pipeline that extracts channel analytics from the YouTube Data API v3, processes them through Staging →
Core warehouse layers in PostgreSQL, and validates data integrity with Soda Core quality gates.

🏗 Architecture

YouTube Data API v3

Extract

Produce JSON DAG

Save

Local JSON File

Trigger

Load

Update DB DAG

Upsert Transform

Upsert

Trigger

Staging Schema

Core Schema

Data Quality DAG

Scan

Soda Core DQ

✨ Key Highlights

Containerised Ecosystem: Designed a production-grade containerised  ELT  pipeline using  Docker Compose , orchestrating
Airflow ,  PostgreSQL , and  Redis  as a fully self-contained ecosystem

Multi-DAG Workflow: Built a multi- DAG   Airflow  workflow that extracts paginated  YouTube Data API v3  responses, serialises
them to timestamped  JSON , and upserts data into a two-layer  PostgreSQL  warehouse

Intelligent Drift Management: Implemented intelligent drift management that automatically detects and removes deleted or private

videos from the database to keep data in sync with the source

Data Quality Gates: Integrated  Soda Core  data quality gates validating  NULL  integrity, duplicate detection, and business logic
rules (e.g.  Likes ≤ Views ) across both  Staging  and  Core  schemas
Automated CI/CD: Delivered a full  CI/CD  pipeline via  GitHub Actions  that builds  Docker  images, injects secrets, and runs
Unit ,  Integration , and  E2E   DAG  tests on every push

🛠 Tech Stack

Category

Tools

Description

Language

Python  Python
Python

Core language for API interaction and data handling

Orchestration

Airflow  Apache Airflow
Airflow

Workflow management and DAG scheduling

Database

PostgreSQL  PostgreSQL
PostgreSQL

Target warehouse for Staging and Core data layers

Quality Control

Soda Core  Soda Core
Soda Core

Data quality testing and automated validation gates

Category

Tools

Description

Infrastructure

Docker  Docker, Docker Compose Containerization for reproducible local and test environments
Docker

Broker/Cache

Redis  Redis
Redis

Message broker for Airflow Celery Executor

CI/CD

GitHub Actions  GitHub Actions
GitHub Actions

Automated testing and deployment pipelines

3. 🏠 Airbnb dbt + Snowflake + Dagster

A comprehensive Modern Data Stack project transforming raw Airbnb data into clean, tested, and documented analytics layers
using dbt on Snowflake, orchestrated by Dagster with SCD Type 2 history tracking.

🏗 Architecture

raw_listings

Raw Data

raw_hosts

raw_reviews

Staging (Ephemeral

src_listings

src_hosts

src_reviews

dim_listings_cleansed

dim_hosts_cleansed

fct_reviews (Incremental

Core Layer

Marts

dim_listings_w_hosts

mart_fullmoon_reviews

✨ Key Highlights

Modern Data Stack: Engineered a complete  Modern Data Stack  pipeline transforming raw  Airbnb  listings, hosts, and reviews
data through  Staging  →  Core  →  Mart  layers using  dbt  on  Snowflake

Historical Tracking: Implemented  SCD Type 2  snapshots using  dbt 's snapshot feature to track historical changes in host and
listing records with full timestamp-based versioning

Incremental Efficiency: Built an incremental  fct_reviews  fact table using surrogate keys, reducing  Snowflake  compute costs by
only processing new records on each run

Data Contracts: Enforced strict data contracts on dimension models with column-level type and nullability constraints, preventing

schema drift in production
Advanced Quality & Lineage: Integrated  Dagster  as the orchestration layer for asset-based scheduling with full lineage tracking,
and used  dbt_expectations  for advanced quality checks including quantile outlier detection

🛠 Tech Stack

Category

Tools

Transformation

dbtdbt  dbt

Description

SQL-based modeling, documentation, and automated testing

Data Warehouse

Snowflake  Snowflake
Snowflake

High-performance cloud storage and compute for analytics

Orchestration

Dagster  Dagster
Dagster

Asset-based orchestration with integrated observability

Data Quality

dbt expectations  dbt_expectations Advanced statistical and regex-based data quality checks
dbt expectations

Environment

Python  Python / uv
Python

Project environment management and custom script execution

4. 🌦 Weather Data Analytics Pipeline

An end-to-end real-time weather analytics pipeline ingesting from the Weatherstack API every minute, transforming data with dbt
inside Docker, and visualizing daily aggregates through Apache Superset.

🏗 Architecture

Weatherstack AP

Apache Airflow

Trigger every 1 min

DockerOperator

api_request.py

dbt

insert_records.py

raw_weather_data

stg_weather_data -

deduplicate & localize

daily_average - Gold Laye

Apache Superset

Dashboards

✨ Key Highlights

Real-Time ELT: Built a real-time  ELT  pipeline ingesting live weather data from the  Weatherstack API  every minute, orchestrated
by  Apache Airflow  with  Redis  as the task message broker

DooD Implementation: Implemented  Docker-out-of-Docker  ( DooD ) by mounting the  Docker socket  into  Airflow , enabling it to
spin up sibling  dbt  containers without rebuilding images on every run
Advanced Deduplication: Developed a  dbt  staging model using  ROW_NUMBER()  window functions to deduplicate  API  results and
convert  UTC  timestamps to city-local time using the  API 's  utc_offset  field
Optimised Materialisation: Materialised a  Gold -layer  daily_average  table aggregating temperature and wind speed per city per
day, optimised for fast  Apache Superset  dashboard queries

Interactive Dashboards: Connected  Apache Superset  to the final  mart  layer, delivering dashboards tracking temperature trends,
wind speed comparisons, and real-time weather status updates

🛠 Tech Stack

Category

Tools

Description

Language

Database

Python  Python
Python

PostgreSQL  PostgreSQL
PostgreSQL

Scripting for API ingestion and custom data processing

Relational storage for raw, staging, and gold analytics layers

Orchestration

Airflow  Apache Airflow
Airflow

Scheduling ingestion tasks and dbt container execution

Category

Tools

Transformation

dbtdbt  dbt

Description

Data modeling and business logic implementation in SQL

Infrastructure

Docker  Docker
Docker

Containerization using DooD (Docker-out-of-Docker) pattern

Visualization

Apache Superset  Apache Superset Real-time analytics dashboards and data exploration
Apache Superset

Broker/Cache

Redis  Redis
Redis

Task queue management for distributed Airflow workers

5. ₿ BTC Whale Alerts — dbt + Snowflake

A Bitcoin transaction analytics pipeline that ingests raw BTC blockchain data into Snowflake, flattens nested transaction outputs,
and surfaces high-value "Whale" wallet activity in Looker Studio.

🏗 Data Lineage

source: btc.btc

stg_btc

stg_btc_outputs

seed: btc_usd_max.cs

stg_btc_outputs_py —

Python Model

stg_btc_transactions

convert_to_usd macro

whale_alerts v1/v2

whale_top_10

Looker Studio Dashboard

✨ Key Highlights

Complex Ingestion: Ingested raw  Bitcoin  blockchain transaction data into  Snowflake  and used  LATERAL FLATTEN  to explode
nested  JSON  output arrays into individual address-value rows

Polyglot dbt Models: Built both  SQL  and  Python   dbt  models side-by-side, using  stg_btc_outputs_py.py  to demonstrate
DataFrame -based flattening as an alternative to  SQL
Whale Mart & Macros: Designed a  whale_alerts  mart table identifying high-value wallets (>10  BTC  transactions), with a custom
Jinja  macro converting  BTC  amounts to  USD  using a seed exchange rate table
Model Versioning: Implemented  dbt  model versioning ( v1 / v2 ) with a  create_latest_version_view  post-hook macro that
automatically updates a  latest  alias to always point to the newest version

CI/CD & Auditing: Established a full  CI/CD  workflow with  GitHub Actions  running  dbt run  +  dbt test  on every pull request,
and an on-run-end hook logging all run metadata to a centralised  Snowflake  audit table

🛠 Tech Stack

Category

Tools

Transformation

dbtdbt  dbt

Description

Core transformation engine for SQL and Python models

Data Warehouse

Snowflake  Snowflake
Snowflake

Centralized data storage with support for Python UDFs

Language

CI/CD

Python  Python
Python

Used for complex data flattening and dbt Python models

GitHub Actions  GitHub Actions Automated dbt runs and quality checks on Pull Requests
GitHub Actions

Visualization

Looker Studio  Looker Studio
Looker Studio

BI layer for surfacing "Whale" wallet activity and trends

6. 🏎 Ergast F1 — Databricks Medallion Architecture

A Databricks-native deep-dive project mastering Medallion Architecture, Unity Catalog governance, and Databricks Workflows
using the Ergast Formula 1 dataset.

🏗 Architecture

Raw JSON Files in ADL

Bronze Schema

Silver Schema — Cleanse

Gold Schema — Analytics

✨ Key Highlights

Governance First: Built a  Databricks -native analytics platform using the  Ergast F1  dataset to master the  Medallion
Architecture  with  Unity Catalog  governance across  Bronze ,  Silver , and  Gold  schemas

Unity Catalog Setup: Configured a dedicated  formula1_dev  catalog in  Unity Catalog  with centralised access control and
schema-level permissions for each data tier

Standardisation Engine: Automated column standardisation in  Silver  transformations including  CamelCase  to  snake_case
renaming and name field concatenation using  PySpark

Analytical Insights: Delivered a  Gold   driver_wins  table by joining drivers and results datasets, filtered for 1st-place finishes to
surface race-winning performance metrics

Workflow Automation: Automated the full pipeline as a 5-step  Databricks Workflow  with job  DAG  scheduling, run history
tracking, and timeline monitoring via the  Databricks  UI

🛠 Tech Stack

Category

Tools

Description

Platform

Databricks  Azure Databricks
Databricks

Unified platform for Spark-based ELT and catalog governance

Processing

Apache Spark  PySpark, Spark SQL Large-scale data processing engine for Medallion transformations
Apache Spark

Storage

Language

Delta Lake  Delta Lake
Delta Lake

Python  Python
Python

Storage layer providing ACID guarantees and Unity Catalog integration

Scripting for automated column renaming and catalog discovery

7. 🏦 Kafka FX Rates Pipeline

A Kafka-driven FX rates streaming demo that produces currency exchange events from a CSV source and consumes them in real
time to render a live analytics "billboard" with percentage change calculations.

🏗 Architecture

rates_sample.csv

Producer Notebook

JSON message

Topic: currency_fx_rate

Consumer Notebook

Analytics Billboard — %

Change vs Yesterday

✨ Key Highlights

Static to Stream: Built a  Kafka -driven streaming pipeline that reads  Foreign Exchange  rate data from a static  CSV  and publishes
it as a live event stream to a  currency_fx_rates  topic

Real-Time Simulation: Implemented a  Python   KafkaProducer  with a 1-second simulated delay between messages, replicating
the behaviour of a real-time financial ticker feed
Live Analytics: Developed a  KafkaConsumer  that listens to the topic in real time, calculates percentage change against hardcoded
previous-day rates, and renders a live analytics billboard in the terminal

Architectural Trade-offs: Demonstrated the architectural trade-offs between batch processing (high latency, bulk files) and stream
processing (millisecond latency, event-driven) using  Kafka  as the central nervous system

Interactive Documentation: Documented the full local setup including  Zookeeper  and  Kafka  server startup, topic creation
commands, and producer/consumer execution steps via  Jupyter  notebooks

🛠 Tech Stack

Category

Tools

Description

Streaming

Language

Apache Kafka  Apache Kafka Distributed event streaming platform for live FX rate production
Apache Kafka

Python  Python
Python

Core logic for Kafka producers and real-time consumer analytics

Environment

Jupyter  Jupyter Notebook
Jupyter

Interactive environment for simulated stream execution and visualization

Library

Pandas  Pandas
Pandas

Data manipulation for percentage change calculations in the consumer

8. 📊 COMAD PCA — Robust Dimensionality Reduction

A research-grade implementation of COMAD PCA, replacing mean-based covariance with Co-Median Absolute Deviation to
achieve outlier-resistant dimensionality reduction, validated across 9 benchmark datasets.

🧮 Mathematical Core

Standard PCA uses mean-based covariance:

Cov(Xi, Xj) = mean ((Xi − ¯Xi)(Xj − ¯Xj))

CoMed(Xi, Xj) = median ((Xi − med(Xi)) ⋅ (Xj − med(Xj)))

COMAD PCA replaces this with:

✨ Key Highlights

Robust Mathematics: Implemented a novel robust  PCA  algorithm replacing mean-based covariance with  Co-Median Absolute
Deviation  ( COMAD ), making dimensionality reduction resistant to outliers and noisy data
Extensive Validation: Validated the approach across 9 benchmark datasets including  Iris ,  Wine ,  MNIST ,  PIMA , and
synthetically contaminated  Gaussian  distributions

Performance Benchmarking: Benchmarked classification performance ( KNN ,  SVM ) on  COMAD -reduced vs standard  PCA -reduced
dimensions, demonstrating accuracy preservation under contamination

Clustering Evaluation: Evaluated clustering quality using  Silhouette Score ,  Davies-Bouldin Index , and  Calinski-Harabasz
Score  to quantify structural preservation after dimensionality reduction

Error Quantitfication: Measured projection divergence using  Frobenius Norm  error, achieving 15–30% robustness improvement
over standard  PCA  on datasets with greater than 5% outlier contamination

🛠 Tech Stack

Category

Tools

Language

Python  Python
Python

Libraries

NumPy  NumPy,
NumPy

Pandas  Pandas,
Pandas

scikit-learn  scikit-
scikit-learn

learn,  Matplotlib

Matplotlib  Matplotlib

Environment

Jupyter  Jupyter
Jupyter

Description

Implementation of the COMAD PCA mathematical
framework

Scientific computing, data handling, benchmarking,
and result visualization

Research environment for algorithm validation and
error analysis

9. 🚲 Bike Rentals — dbt + Snowflake

A beginner dbt project modeling bike rental data (weather + trips) in Snowflake using Fact/Dimension tables, Jinja macros, and dbt

Cloud with integrated Git version control.

✨ Key Highlights

Kimball Methodology: Modelled bike rental data (weather conditions + trip records) in  Snowflake  following  Kimball -style  Fact
and  Dimension  table design patterns

Zero-Config Cloud: Used  dbt Cloud  for zero-configuration environment management, handling all  Snowflake  connection profiles
and credential storage natively without local setup

Dynamic Dependency: Leveraged  Jinja  templating with  {{ source() }}  references throughout models for clean dependency
tracking and dynamic SQL compilation

Native Deduplication: Applied  Snowflake -native  QUALIFY ROW_NUMBER() OVER (...)  syntax directly in  dbt  models for efficient
in-query deduplication

Integrated Version Control: Maintained full version control via  dbt Cloud 's integrated  Git  workflow, committing to  dev  and
master  branches with data loaded into  Snowflake  stages via  Snow CLI

🛠 Tech Stack

Category

Tools

Description

Transformation

dbtdbt  dbt Cloud

Managing SQL models and connection profiles for bike rental analytics

Data Warehouse

Snowflake  Snowflake Target storage for dimensional modeling (Kimball methodology)
Snowflake

10. 📈 Adventure Works — Power BI DAX Dashboard

A sales analytics dashboard for the Adventure Works dataset featuring advanced DAX measures: SUMX iterators, CALCULATE
filter overrides, Time Intelligence functions, and dynamic 110% growth targets.

✨ Key Highlights

Advanced DAX Logic: Built a sales analytics dashboard on the  Adventure Works  dataset, implementing advanced  DAX  measures
including  SUMX  iterators for row-level revenue calculation using  RELATED  for cross-table price resolution

Time Intelligence: Developed  Time Intelligence  measures including  DATEADD  for previous month comparisons,  DATESYTD  for
cumulative year-to-date revenue, and  DATESINPERIOD  for a rolling 90-day profit window

Goal Attainment: Created a dynamic revenue target measure calculating 110% of the previous month's revenue to display goal
attainment on visuals

Filter Context Mastery: Used  CALCULATE  with explicit category filter overrides to isolate bike-specific return metrics, and  ALL()  to
remove filter context for accurate percentage-of-total calculations

UX & Visual Design: Designed an interactive report layout with slicers,  KPI  cards, and trend line visuals enabling self-serve
exploration of sales, returns, and profit performance

🛠 Tech Stack

Category

Tools

Description

Visualization

Power BI  Power BI Business intelligence platform for interactive sales dashboards
Power BI

Languages

DAX, M-Code

Advanced logic for time intelligence and ETL data cleaning

11. 🗄 SQL Practice & Revision

A structured SQL learning repository covering MySQL fundamentals through advanced topics, organized as numbered scripts for

progressive skill-building.

✨ Key Highlights

Progressive Learning Path: Structured a comprehensive  MySQL  learning repository with 16 numbered scripts progressing from
basic  CRUD  operations through to advanced analytical  SQL  concepts

Foundational CRUD: Covered core data manipulation including  SELECT ,  INSERT ,  UPDATE ,  DELETE  with data type handling for
DATE ,  DECIMAL ,  DATETIME , and  TIMESTAMP  columns

Relational Mastery: Practised complex  JOIN  patterns across one-to-many and many-to-many relationships using  INNER ,  LEFT ,
and  RIGHT JOIN  with foreign key constraints

Analytical Summarisation: Applied aggregate functions ( COUNT ,  SUM ,  AVG ,  MIN ,  MAX ) with  GROUP BY ,  HAVING , and  WITH
ROLLUP  for multi-level summarisation

Advanced SQL Patterns: Mastered advanced window functions including  RANK() ,  LEAD() ,  LAG() , and  PARTITION BY  for
analytical queries, alongside  VIEWS  for reusable query abstraction

🛠 Tech Stack

Category

Tools

Description

Database

MySQL  MySQL Relational database engine used for complex SQL script execution
MySQL

Language

SQLSQL  SQL

Target language for window functions, joins, and data manipulation practice

Built with ❤ by Sagar Marthandan

G I T H U B

S A G A R M A R T H A N D A N

