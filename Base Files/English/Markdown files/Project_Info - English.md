|  |  |
| --- | --- |
|  |  |

**PROJECTS**

**Star Schema for Enterprise Sales Analytics. *Tools****: Power BI, Power Query (M), DAX, SQL, KPI, BI, Data Modeling, Stakeholder Reporting, Process Analysis*

* Designed a Star Schema data model structuring sales, customer, and product data into a query-ready foundation, applying dimensional modeling best practices across 1 fact table and seven-dimension tables.
* Built KPI-driven DAX measures surfacing revenue, customer behavior, and product performance metrics — enabling stakeholder reporting and evidence-based decisions without ad-hoc data requests.
* Delivered audience-specific Power BI dashboards with data analytics views, consolidating redundant metrics to retain only non-duplicated KPIs in the final reporting layer.

**Bitcoin Analytics Engineering Data Transformation Pipelines. *Tools****: AWS, S3, IAM, Snowflake, RBAC, dbt, SQL, Jinja, github actions, Data catalogue*

* Implemented scalable multi-layered auditable ELT dbt pipelines transforming nested Bitcoin JSON from AWS S3 buckets into dimensional models for financial data analytics, transaction pattern analysis, and anomaly detection.
* Reduced processing overhead by optimizing complex flattening logic using Python-based dbt models and Snowflake LATERAL FLATTEN, cutting transformation steps on large nested payloads.
* Standardized governance and CI/CD via custom Jinja macros for currency logic, automated dbt test suites (unique, not-null), and GitHub Actions deployment pipelines.

**End-To-End Formula One Data Processing. Tools:** *Azure Entra RBAC, Azure Blob, Azure Databricks, PySpark, Delta Lake, Data Lake, ADF, ADLS Gen2.*

* Designed and implemented an end-to-end ELT pipeline using Azure Databricks and PySpark, applying Medallion Architecture (Bronze → Silver → Gold) across ADLS Gen2 for scalable batch data processing.
* Enforced role-based access control via Azure Entra RBAC and Unity Catalog across all pipeline layers, ensuring data security and governance at scale.
* Integrated Azure Databricks with Azure Data Factory to build trigger-based dataflows, automating incremental data loading and job orchestration across the Lakehouse.

**Master Thesis: Subspace Poisoning in High Dimensional Data. *Tools:*** *Python, scikit-learn, NumPy, pandas, Jupyter, PCA, KNN, SVM*

* Developed a robust ML pipeline for anomaly detection in high-dimensional data – implemented PCA-based dimensionality reduction with Co-Median Absolute Deviation, benchmarked across 5 datasets with up to 30% injected contamination rate.
* Trained and evaluated classification (KNN, SVM) and clustering models – achieved up to 12% improvement in Silhouette Score and measurably lower Davies-Bouldin Index vs. standard PCA under contaminated conditions.
* Quantified projection robustness via Frobenius Norm – demonstrated up to 25% reduction in subspace distortion under data poisoning scenarios; results documented in reproducible Jupyter Notebooks.

**Kafka FX Rates stream Processing.** *Tools: Python, Apache Kafka, Pandas, Jupyter.*

* Built a Kafka Producer-Consumer pipeline to stream Foreign Exchange rates from CSV, serializing FX events to JSON and publishing to a Kafka topic to simulate real-time data flow.
* Developed a real-time analytics consumer calculating percentage change against previous-day benchmark rates, demonstrating sub-second latency over traditional batch approaches.
* Documented local Kafka + Zookeeper setup, topic creation, and execution steps through interactive Jupyter notebooks for reproducibility

**End-To-End Weather Data Analytics Pipeline.** *Tools: Python, Apache Airflow, dbt, PostgreSQL, Docker, Redis, Apache Superset, Linux, WSL.*

* Engineered a containerized ELT pipeline using Docker Compose, ingesting real-time weather data from the Weatherstack REST API into PostgreSQL, orchestrated by Airflow DAGs with Redis as a fault-tolerant message broker.
* Implemented Docker-out-of-Docker execution in Airflow to trigger dbt transformations in sibling containers — eliminating the need to rebuild runtime images on each run.
* Materialized a gold-layer aggregate table consumed by Apache Superset dashboards for temperature trend, wind speed, and real-time weather analytics across multiple locations.

**Bike Rentals Data Transformation Pipeline.** *Tools: dbt Cloud, Snowflake, SQL, Jinja, Git, ETL*

* Modeled bike rental and weather datasets in Snowflake using Kimball-style fact and dimension table design patterns with dbt Cloud, applying source-based dependency management for maintainable SQL workflows.
* Applied Snowflake-native QUALIFY and ROW\_NUMBER() logic inside dbt models to implement efficient in-query deduplication without post-processing steps.
* Maintained version-controlled development through integrated Git workflows with staged data loading across Snowflake environments using Jinja-templated macros.

**YouTube End-To-End Analytics Data Pipeline.** *Tools: Python, Apache Airflow, PostgreSQL, Docker, Redis, Soda Core, Pytest, GitHub Actions, CI/CD*

* Engineered a production-grade containerized ETL platform using Docker Compose, orchestrating Airflow, PostgreSQL, and Redis as a self-contained, version-controlled workflow environment.
* Built multi-DAG Airflow workflows to extract paginated YouTube Data API v3 responses and upsert records into staging and core PostgreSQL layers, including drift management to remove deleted/private videos.
* Enforced data quality and release reliability via Soda Core validation checks and GitHub Actions pipelines covering unit, integration, and end-to-end DAG tests.

**Airbnb Analytics Engineering Modern Data Stack Pipeline.** *Tools:* *dbt, Snowflake, Dagster, Python, dbt\_expectations (Great Expectation), SQL, ELT*

* Built a complete Modern Data Stack ELT pipeline applying dimensional modeling and data modeling best practices across staging, core, and mart layers using dbt on Snowflake.
* Implemented SCD Type 2 snapshots with timestamp-based versioning to support customer behavior analysis and track historical changes across 3 data layers — enabling product analytics use cases.
* Improved warehouse efficiency with incremental fact models and surrogate keys, cutting compute by processing only net-new review records; validated production quality via Dagster scheduling and dbt\_expectations checks, supporting stakeholder reporting SLAs.

**End-To-End Cloud Data Analytics Pipeline – NYC Taxi 2025.** *Tools: Python, Apache Airflow, Airbyte, dbt, BigQuery, GCP, Docker, Terraform, CI/CD, SQL, Claude CLI (VS Code)*

* Engineered a production-grade ELT pipeline ingesting NYC Taxi Trip Records (2025) via Airbyte into Google BigQuery, orchestrated end-to-end with Apache Airflow DAGs in a Dockerized environment for full reproducibility – developed using Claude Code in VS Code for AI-assisted pipeline architecture and code generation.
* Modeled raw BigQuery data through dbt mart layers — delivering KPI summaries across monthly trip volumes, route performance, payment breakdowns, and demand forecasting analytics using incremental materialization and window functions.
* Provisioned GCP infrastructure (BigQuery, IAM) via Terraform (IaC) and enforced quality with dbt test suites + automated CI/CD via GitHub Actions on every pull request.

**RAG PDF Query System. *Tools*:** *Python, LangChain, OpenAI Embeddings, FAISS, PyPDF2, TikToken, Google Colab*

* Built an end-to-end Retrieval-Augmented Generation (RAG) pipeline ingesting PDF documents via PyPDF2, segmenting raw text with CharacterTextSplitter (chunk_size=1000, overlap=200), and indexing OpenAI Embeddings into a local FAISS vector store for sub-millisecond semantic similarity search.
* Implemented a LangChain QA Chain with a Stuff Document strategy – dynamically retrieving top-K relevant text chunks from FAISS and injecting them into the LLM context prompt for grounded, high-fidelity answers to complex domain-specific queries.
* Secured API credential management via dynamic runtime prompting (getpass) and Google Colab Secrets; full execution sequence from Drive mounting to vector indexing and conversational retrieval documented in a reproducible Jupyter Notebook.

**TECHNICAL SKILLS**

**Programming & Query Languages:** Python, SQL, Advanced SQL (CTEs, Window Functions, Joins), Spark SQL, PySpark, DAX, Power Query (M), Jinja

**Data Engineering & Transformation:** dbt, Apache Airflow, Dagster, Airbyte, ETL/ELT, Incremental Modeling, SCD Type 2, Dimensional Modeling, Data Modelling, Star Schema, Medallion Architecture

**Cloud, Warehousing & Platforms:** Snowflake, Microsoft, Azure, Microsoft Fabric, Azure Databricks, Delta Lake, ADLS Gen2, Azure Data Factory, Azure Key Vault, Unity Catalog, PostgreSQL, AWS: S3, IAM, EC2, Google BigQuery, GCP, Terraform (IaC), Docker

**Data Quality, Governance & CI/CD:** Soda Core, dbt Tests, GitHub Actions, GitLab, RBAC, Data Governance, Data Lineage, Data Catalogue, Monitoring & Alerting

**Streaming & Distributed Systems:** Apache Kafka, Redis, PySpark

**BI & Visualization:** Power BI, Apache Superset, Looker Studio, Plotly, Matplotlib, Seaborn, Microsoft Excel, Tableau (familiar)

**AI & Web Extraction:** Retrieval-Augmented Generation (RAG), LangChain, LangGraph, BeautifulSoup, Requests, REST APIs, JSON/HTML/PDF parsing

|  |  |
| --- | --- |
|  |  |

**PROJECTS**

**Star Schema for Enterprise Sales Analytics. *Tools****: Power BI, Power Query (M), DAX, SQL, KPI, BI, Data Modeling, Stakeholder Reporting, Process Analysis*

* Designed a Star Schema data model structuring sales, customer, and product data into a query-ready foundation, applying dimensional modeling best practices across 1 fact table and seven-dimension tables.
* Built KPI-driven DAX measures for revenue, customer, and product metrics, then delivered audience-specific Power BI dashboards consolidating non-duplicated KPIs for stakeholder reporting and evidence-based decisions.

**Bitcoin Analytics Engineering Data Transformation Pipelines. *Tools****: AWS, S3, IAM, Snowflake, RBAC, dbt, SQL, Jinja, github actions, Data catalogue*

* Implemented scalable multi-layered auditable ELT dbt pipelines transforming nested Bitcoin JSON from AWS S3 buckets into dimensional models for financial data analytics, transaction pattern analysis, and anomaly detection.
* Optimized flattening logic using Python-based dbt models and Snowflake LATERAL FLATTEN to cut processing overhead; standardized CI/CD via Jinja macros, automated dbt test suites, and GitHub Actions deployment pipelines.

**End-To-End Formula One Data Processing. Tools:** *Azure Entra RBAC, Azure Blob, Azure Databricks, PySpark, Delta Lake, Data Lake, ADF, ADLS Gen2.*

* Designed and implemented an end-to-end ELT pipeline using Azure Databricks and PySpark, applying Medallion Architecture (Bronze → Silver → Gold) across ADLS Gen2 for scalable batch data processing.
* Enforced role-based access control via Azure Entra RBAC and Unity Catalog; integrated Azure Data Factory trigger-based dataflows for automated incremental loading and job orchestration across the Lakehouse.

**Master Thesis: Subspace Poisoning in High Dimensional Data. *Tools:*** *Python, NumPy, pandas, scikit-learn, Jupyter.*

* Developed a robust ML pipeline for anomaly detection – PCA-based dimensionality reduction with Co-Median Absolute Deviation benchmarked across 5 datasets at up to 30% contamination rate; achieved up to 12% improvement in Silhouette Score over standard PCA
* Trained classification (KNN, SVM) and clustering models evaluated with Silhouette Score, Davies-Bouldin Index and Frobenius Norm – demonstrated up to 25% reduction in subspace distortion under real-world data poisoning scenarios.

**Kafka FX Rates stream Processing.** *Tools: Python, Apache Kafka, Pandas, Jupyter.*

* Built a Kafka Producer-Consumer pipeline to stream Foreign Exchange rates from CSV, serializing FX events to JSON and publishing to a Kafka topic to simulate real-time data flow.
* Developed a real-time analytics consumer calculating percentage change against previous-day benchmark rates, demonstrating sub-second latency over traditional batch approaches.

**End-To-End Weather Data Analytics Pipeline.** *Tools: Python, Apache Airflow, dbt, PostgreSQL, Docker, Redis, Apache Superset, Linux, WSL.*

* Engineered a containerized ELT pipeline using Docker Compose, ingesting real-time weather data from the Weatherstack REST API into PostgreSQL, orchestrated by Airflow DAGs with Redis as a fault-tolerant message broker.
* Implemented Docker-out-of-Docker execution in Airflow to trigger dbt transformations in sibling containers, materializing a gold-layer aggregate table consumed by Apache Superset dashboards for temperature, wind speed, and multi-location analytics.

**Bike Rentals Data Transformation Pipeline.** *Tools: dbt Cloud, Snowflake, SQL, Jinja, Git, ETL*

* Modeled bike rental and weather datasets in Snowflake using Kimball-style fact and dimension table design patterns with dbt Cloud, applying source-based dependency management for maintainable SQL workflows.
* Applied Snowflake-native QUALIFY and ROW\_NUMBER() for in-query deduplication, and maintained version-controlled workflows via Git with staged loading across environments using Jinja-templated macros.

**YouTube End-To-End Analytics Data Pipeline.** *Tools: Python, Apache Airflow, PostgreSQL, Docker, Redis, Soda Core, Pytest, GitHub Actions, CI/CD*

* Engineered a production-grade containerized ETL platform using Docker Compose, orchestrating Airflow, PostgreSQL, and Redis as a self-contained, version-controlled workflow environment.
* Built multi-DAG Airflow workflows to extract paginated YouTube Data API v3 responses and upsert records into staging and core PostgreSQL layers — with drift management, Soda Core data quality checks, and GitHub Actions CI/CD covering unit, integration, and end-to-end tests.

**Airbnb Analytics Engineering Modern Data Stack Pipeline.** *Tools:* *dbt, Snowflake, Dagster, Python, dbt\_expectations (Great Expectation), SQL, ELT*

* Built a complete Modern Data Stack ELT pipeline applying dimensional modeling and data modeling best practices across staging, core, and mart layers using dbt on Snowflake.
* Implemented SCD Type 2 snapshots with timestamp-based versioning for historical change tracking; improved warehouse efficiency with incremental fact models and surrogate keys, validated by Dagster scheduling and dbt\_expectations checks to meet stakeholder reporting SLAs.

**End-To-End Cloud Data Analytics Pipeline – NYC Taxi 2025.** *Tools: Python, Apache Airflow, Airbyte, dbt, BigQuery, GCP, Docker, Terraform, CI/CD, SQL, Claude CLI (VS Code)*

* Engineered a production-grade ELT pipeline ingesting NYC Taxi Trip Records (2025) via Airbyte into Google BigQuery, orchestrated with Apache Airflow DAGs in a Dockerized environment – developed using Claude Code in VS Code for AI-assisted architecture, dbt mart layer modeling, and KPI delivery across trip volumes, route performance, payment breakdowns, and demand forecasting.
* Provisioned GCP infrastructure (BigQuery, IAM) via Terraform (IaC) and enforced data quality with dbt test suites + automated CI/CD via GitHub Actions on every pull request.

**RAG PDF Query System. *Tools*:** *Python, LangChain, OpenAI Embeddings, FAISS, PyPDF2, TikToken, Google Colab*

* Built an end-to-end RAG pipeline ingesting PDF documents via PyPDF2, chunking raw text with CharacterTextSplitter, and indexing OpenAI Embeddings into a local FAISS vector store – enabling sub-millisecond semantic similarity search across dense academic and commercial documents.
* Implemented a LangChain Stuff Document QA Chain for dynamic top-K context retrieval and grounded LLM response generation; API credentials secured via getpass and Google Colab Secrets with full execution documented in a reproducible Jupyter Notebook.

**TECHNICAL SKILLS**

**Programming & Query Languages:** Python, SQL, Advanced SQL (CTEs, Window Functions, Joins), Spark SQL, PySpark, DAX, Power Query (M), Jinja

**Data Engineering & Transformation:** dbt, Apache Airflow, Dagster, Airbyte, ETL/ELT, Incremental Modeling, SCD Type 2, Dimensional Modeling, Data Modelling, Star Schema, Medallion Architecture

**Cloud, Warehousing & Platforms:** Snowflake, Microsoft, Azure, Microsoft Fabric, Azure Databricks, Delta Lake, ADLS Gen2, Azure Data Factory, Azure Key Vault, Unity Catalog, PostgreSQL, AWS: S3, IAM, EC2, Google BigQuery, GCP, Terraform (IaC), Docker

**Data Quality, Governance & CI/CD:** Soda Core, dbt Tests, GitHub Actions, GitLab, RBAC, Data Governance, Data Lineage, Data Catalogue, Monitoring & Alerting

**Streaming & Distributed Systems:** Apache Kafka, Redis, PySpark

**BI & Visualization:** Power BI, Apache Superset, Looker Studio, Plotly, Matplotlib, Seaborn, Microsoft Excel, Tableau (familiar)

**AI & Web Extraction:** Retrieval-Augmented Generation (RAG), LangChain, LangGraph, BeautifulSoup, Requests, REST APIs, JSON/HTML/PDF parsing
