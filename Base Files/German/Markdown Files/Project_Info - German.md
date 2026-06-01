|  |  |
| --- | --- |
|  |  |

**PROJEKTE**

**Star Schema for Enterprise Sales Analytics. *Tools****: Power BI, Power Query (M), DAX, SQL, KPI, BI, Data Modeling, Stakeholder Reporting, Process Analysis*

* Entwurf eines Star-Schema-Datenmodells für Verkaufs-, Kunden- und Produktdaten – mit Dimensional Modeling Best Practices über 1 Faktentabelle und 7 Dimensionstabellen.
* Entwicklung von KPI-basierten DAX-Measures für Umsatz, Kundenverhalten und Produktleistung – für Stakeholder Reporting und datenbasierte Entscheidungen ohne Ad-hoc-Anfragen.
* Erstellung zielgruppenspezifischer Power BI Dashboards mit Data Analytics Views – Konsolidierung redundanter Metriken auf nicht-duplizierte KPIs in der finalen Reporting-Schicht.

**Bitcoin Scalable Data Transformation Pipelines. *Tools****: AWS, S3, IAM, Snowflake, Data Security, RBAC, dbt, SQL, Jinja, github actions, Data catalogue*

* Entwicklung mehrschichtiger, revisionssicherer ELT-Pipelines mit dbt – Umwandlung von verschachtelten Bitcoin-JSON-Daten aus AWS S3 in Dimensional Models für Financial Data Analytics und Anomaly Detection.
* Optimierung der Verarbeitungslogik mit Python-basierten dbt-Modellen und Snowflake LATERAL FLATTEN – weniger Transformationsschritte bei großen Datenmengen.
* Standardisierung von Governance und CI/CD mit Jinja-Makros, automatisierten dbt-Tests und GitHub Actions Deployment-Pipelines.

**End-To-End Formula One Data Processing. Tools:** *Azure Entra RBAC, Azure Blob, Azure Databricks, PySpark, Delta Lake, Data Lake, ADF, ADLS Gen2.*

* Entwurf und Implementierung einer End-to-End ELT-Pipeline mit Azure Databricks und PySpark – Medallion Architecture (Bronze → Silver → Gold) über ADLS Gen2 für skalierbare Batch-Datenverarbeitung.
* Durchsetzung von rollenbasierter Zugriffskontrolle (RBAC) via Azure Entra und Unity Catalog über alle Pipeline-Schichten – für Data Security und Governance.
* Integration von Azure Databricks mit Azure Data Factory für trigger-basierte Datenflüsse – Automatisierung von Incremental Data Loading und Job Orchestration im Lakehouse.

**Master Thesis: Subspace Poisoning in High Dimensional Data. *Tools:*** *Python, NumPy, pandas, scikit-learn, Jupyter.*

* Robuste ML-Pipeline zur Anomalieerkennung in hochdimensionalen Daten entwickelt – PCA-basierte Dimensionsreduktion mit Co-Median Absolute Deviation implementiert bis zu 30% injizierter Kontaminationsrate benchmarkt.
* Klassifikations- (KNN, SVM) und Clustering-Modelle trainiert und evaluiert – bis zu 12% Verbesserung im Silhouette Score und messbar niedrigerer Davies-Bouldin Index gegenüber Standard-PCA unter verschmutzten Datenbedingungen erzielt.
* Projektionsrobustheit via Frobenius Norm quantifiziert – bis zu 25% Reduktion der Subraum-Verzerrung unter Data-Poisoning-Szenarien nachgewiesen; Ergebnisse in reproduzierbaren Jupyter Notebooks dokumentiert.

**Kafka FX Rates stream Processing.** *Tools: Python, Apache Kafka, Pandas, Jupyter.*

* Aufbau einer Kafka Producer-Consumer-Pipeline zur Echtzeit-Übertragung von Wechselkursdaten aus CSV – Serialisierung als JSON und Veröffentlichung in einem Kafka Topic.
* Entwicklung eines Echtzeit-Analytics-Consumers zur Berechnung prozentualer Änderungen gegenüber Vortags-Benchmarks – Sub-Sekunden-Latenz gegenüber klassischen Batch-Ansätzen.
* Dokumentation des lokalen Kafka + Zookeeper-Setups und der Ausführungsschritte in interaktiven Jupyter Notebooks für Reproduzierbarkeit.

**End-To-End Weather Data Analytics Pipeline.** *Tools: Python, Apache Airflow, dbt, PostgreSQL, Docker, Redis, Apache Superset, Linux, WSL.*

* Entwicklung einer containerisierten ELT-Pipeline mit Docker Compose – Echtzeit-Wetterdaten aus der Weatherstack REST API in PostgreSQL, orchestriert mit Airflow DAGs und Redis als fehlertoleranter Message Broker.
* Implementierung von Docker-out-of-Docker-Ausführung in Airflow zur Auslösung von dbt-Transformationen in Geschwister-Containern – kein Neuaufbau von Runtime-Images bei jedem Durchlauf.
* Materialisierung einer Gold-Layer Aggregationstabelle für Apache Superset Dashboards – Temperaturtrends, Windgeschwindigkeit und Echtzeit-Wetteranalysen über mehrere Standorte.

**Bike Rentals Data Transformation Pipeline.** *Tools: dbt Cloud, Snowflake, SQL, Jinja, Git, ETL*

* Modellierung von Fahrradvermietungs- und Wetterdaten in Snowflake mit Kimball-Stil Fakt- und Dimensionstabellen via dbt Cloud – quellbasiertes Abhängigkeitsmanagement für wartbare SQL-Workflows.
* Anwendung von Snowflake-nativer QUALIFY- und ROW\_NUMBER()-Logik in dbt-Modellen für effiziente In-Query-Deduplizierung ohne nachgelagerte Verarbeitungsschritte.
* Versionskontrollierte Entwicklung mit Git-Workflows und stufenweisem Datenladen über Snowflake-Umgebungen mit Jinja-Makros.

**YouTube End-To-End Data Pipeline.** *Tools: Python, Apache Airflow, PostgreSQL, Docker, Redis, Soda Core, Pytest, GitHub Actions, CI/CD*

* Entwicklung einer produktionsreifen, containerisierten ETL-Plattform mit Docker Compose – Orchestrierung von Airflow, PostgreSQL und Redis als versionskontrollierte Umgebung.
* Aufbau von Multi-DAG Airflow-Workflows zur Extraktion von YouTube Data API v3-Daten und zum Upsert in PostgreSQL-Schichten inkl. Drift Management.
* Datenqualität und Deployment-Stabilität mit Soda Core und GitHub Actions Pipelines (Unit, Integration, End-to-End DAG Tests) sichergestellt.

**Airbnb Modern Data Stack Pipeline.** *Tools:* *dbt, Snowflake, Dagster, Python, dbt\_expectations (Great Expectation), SQL, ELT*

* Aufbau einer vollständigen Modern Data Stack ELT-Pipeline mit Dimensional Modeling und Data Modeling Best Practices über Staging-, Core- und Mart-Schichten mit dbt auf Snowflake.
* Implementierung von SCD Type 2 Snapshots mit Zeitstempel-Versionierung für historische Kundenanalysen über 3 Datenschichten.
* Verbesserung der Warehouse-Effizienz durch Incremental Fact Models und Surrogate Keys. Qualitätssicherung via Dagster-Scheduling und dbt\_expectations-Prüfungen.

**End-To-End Cloud Data Analytics Pipeline – NYC Taxi 2025.** *Tools: Python, Apache Airflow, Airbyte, dbt, BigQuery, GCP, Docker, Terraform, CI/CD, SQL, Claude CLI (VS Code)*

* Produktionsreife ELT Pipeline entwickelt – NYC Taxi Trip Records (2025) via Airbyte in Google BigQuery geladen und End-to-End mit Apache Airflow DAGs in einer Dockerisierten Umgebung orchestriert; Pipeline-Architektur und Code-Generierung mit Claude Code in VS Code als KI-gestütztem Entwicklungswerkzeug umgesetzt.
* Rohdaten aus BigQuery durch dbt Mart Layer modelliert – KPI Summaries (monatliche Trip Volumes, Route Performance, Zahlungsanalyse, Demand Forecasting) mit Incremental Materialization und Window Functions geliefert.
* GCP-Infrastruktur (BigQuery, IAM) via Terraform (IaC) bereitgestellt; Datenqualität durch dbt Test Suites und automatisiertes CI/CD via GitHub Actions bei jedem Pull Request sichergestellt.

**RAG PDF Query System. *Tools*:** *Python, LangChain, OpenAI Embeddings, FAISS, PyPDF2, TikToken, Google Colab*

* End-to-End Retrieval-Augmented Generation (RAG) Pipeline entwickelt – PDF-Dokumente via PyPDF2 eingelesen, Rohtexte mit CharacterTextSplitter (chunk_size=1000, overlap=200) segmentiert und OpenAI Embeddings in einen lokalen FAISS Vektorindex für semantische Sub-Millisekunden-Suche geladen.
* LangChain QA Chain mit Stuff-Document-Strategie implementiert – Top-K relevante Textsegmente dynamisch aus FAISS abgerufen und in den LLM-Kontext injiziert für präzise, domänenspezifische Antworten mit hoher Kontexttreue.
* API-Credential-Management via dynamischem Runtime-Prompting (getpass) und Google Colab Secrets abgesichert; vollständige Ausführungssequenz von Drive-Mounting über Vektorindexierung bis zur konversationellen Abfrage in reproduzierbaren Jupyter Notebooks dokumentiert.

**TECHNISCHE FÄHIGKEITEN**

**Programmier- & Abfragesprachen:** Python, SQL, Advanced SQL (CTEs, Window Functions, Joins), Spark SQL, PySpark, DAX, Power Query (M), Jinja

**Data Engineering & Transformation:** dbt, Apache Airflow, Dagster, Airbyte, ETL/ELT, Incremental Modeling, SCD Type 2, Dimensional Modeling, Data Modelling, Star Schema, Medallion Architecture

**Cloud, Data Warehousing & Plattformen:** Snowflake, Microsoft, Azure, Microsoft Fabric, Azure Databricks, Delta Lake, ADLS Gen2, Azure Data Factory, Azure Key Vault, Unity Catalog, PostgreSQL, AWS: S3, IAM, EC2, Google BigQuery, GCP, Terraform (IaC), Docker

**Datenqualität, Governance & CI/CD:** Soda Core, dbt Tests, GitHub Actions, GitLab, RBAC, Data Governance, Data Lineage, Data Catalogue, Monitoring & Alerting

**Streaming & Verteilte Systeme:** Apache Kafka, Redis, PySpark

**BI & Datenvisualisierung:** Power BI, Apache Superset, Looker Studio, Plotly, Matplotlib, Seaborn, Microsoft Excel, Tableau (familiar)

**KI & Web-Extraktion:** Retrieval-Augmented Generation (RAG), LangChain, LangGraph, BeautifulSoup, Requests, REST APIs, JSON/HTML/PDF parsing

|  |  |
| --- | --- |
|  |  |

**PROJEKTE**

**Star Schema for Enterprise Sales Analytics. *Tools****: Power BI, Power Query (M), DAX, SQL, KPI, BI, Data Modeling, Stakeholder Reporting, Process Analysis*

* Entwurf eines Star Schema Datenmodells mit Sales-, Kunden- und Produktdaten als query-ready Foundation – mit Dimensional Modeling Best Practices über 1 Fact Table und sieben Dimension Tables.
* KPI-basierte DAX Measures für Umsatz-, Kunden- und Produktmetriken erstellt; zielgruppenspezifische Power BI Dashboards mit konsolidierten KPIs für Stakeholder Reporting und datenbasierte Entscheidungen geliefert.

**Bitcoin Analytics Engineering Data Transformation Pipelines. *Tools****: AWS, S3, IAM, Snowflake, RBAC, dbt, SQL, Jinja, github actions, Data catalogue*

* Skalierbare, mehrschichtige und prüfbare ELT dbt Pipelines entwickelt, die verschachtelte Bitcoin JSON Daten aus AWS S3 Buckets in Dimensional Models für Financial Data Analytics, Transaction Pattern Analysis und Anomaly Detection umwandeln.
* Flattening-Logik mit Python-basierten dbt Models und Snowflake LATERAL FLATTEN optimiert; CI/CD durch Jinja Macros, automatisierte dbt Test Suites und GitHub Actions Deployment Pipelines standardisiert.

**End-To-End Formula One Data Processing. Tools:** *Azure Entra RBAC, Azure Blob, Azure Databricks, PySpark, Delta Lake, Data Lake, ADF, ADLS Gen2.*

* End-to-End ELT Pipeline mit Azure Databricks und PySpark entwickelt – Medallion Architecture (Bronze → Silver → Gold) über ADLS Gen2 für skalierbares Batch Data Processing umgesetzt.
* Role-Based Access Control via Azure Entra RBAC und Unity Catalog eingerichtet; Azure Data Factory trigger-basierte Dataflows für automatisches Incremental Loading und Job Orchestration im Lakehouse integriert.

**Master Thesis: Subspace Poisoning in High Dimensional Data. *Tools:*** *Python, NumPy, pandas, scikit-learn, Jupyter.*

* Robuste ML-Pipeline zur Anomalieerkennung entwickelt – PCA-basierte Dimensionsreduktion mit Co-Median Absolute Deviation über 5 Datensätze bei bis zu 30% Kontaminationsrate benchmarkt; bis zu 12% Verbesserung im Silhouette Score gegenüber Standard-PCA erzielt.
* Klassifikations- (KNN, SVM) und Clustering-Modelle mit Silhouette Score, Davies-Bouldin Index und Frobenius Norm evaluiert – bis zu 25% Reduktion der Subraum-Verzerrung unter realen Data-Poisoning-Szenarien nachgewiesen.

**Kafka FX Rates stream Processing.** *Tools: Python, Apache Kafka, Pandas, Jupyter.*

* Kafka Producer-Consumer Pipeline entwickelt, um Foreign Exchange Rates aus CSV zu streamen – FX Events als JSON serialisiert und in ein Kafka Topic veröffentlicht, um Real-Time Data Flow zu simulieren.
* Real-Time Analytics Consumer entwickelt, der prozentuale Änderungen gegenüber Vortags-Benchmark-Rates berechnet – Sub-Second Latency im Vergleich zu traditionellen Batch-Ansätzen nachgewiesen.

**End-To-End Weather Data Analytics Pipeline.** *Tools: Python, Apache Airflow, dbt, PostgreSQL, Docker, Redis, Apache Superset, Linux, WSL.*

* Containerisierte ELT Pipeline mit Docker Compose entwickelt – Wetterdaten von der Weatherstack REST API in PostgreSQL geladen, orchestriert durch Airflow DAGs mit Redis als fehlertoleranten Message Broker.
* Docker-out-of-Docker Ausführung in Airflow implementiert, um dbt Transformations in Sibling Containers auszulösen; Gold-Layer Aggregate Table für Apache Superset Dashboards materialisiert – für Temperatur-, Windgeschwindigkeits- und Standort-Analytics.

**Bike Rentals Data Transformation Pipeline.** *Tools: dbt Cloud, Snowflake, SQL, Jinja, Git, ETL*

* Fahrradverleih- und Wetterdaten in Snowflake mit Kimball-style Fact und Dimension Tables in dbt Cloud modelliert – Source-Based Dependency Management für wartbare SQL Workflows eingesetzt.
* Snowflake-native QUALIFY und ROW\_NUMBER() für In-Query Deduplication verwendet; versionskontrollierte Workflows per Git mit gestaffeltem Loading über Snowflake Umgebungen durch Jinja-Macros umgesetzt.

**YouTube End-To-End Analytics Data Pipeline.** *Tools: Python, Apache Airflow, PostgreSQL, Docker, Redis, Soda Core, Pytest, GitHub Actions, CI/CD*

* Produktionsreife containerisierte ETL Plattform mit Docker Compose entwickelt – Airflow, PostgreSQL und Redis als vollständige, versionskontrollierte Workflow-Umgebung orchestriert.
* Multi-DAG Airflow Workflows für paginierte YouTube Data API v3 Antworten und Upsert in Staging- und Core-PostgreSQL-Layer gebaut – mit Drift Management, Soda Core Data Quality Checks und GitHub Actions CI/CD für Unit-, Integrations- und End-to-End-Tests.

**Airbnb Analytics Engineering Modern Data Stack Pipeline.** *Tools:* *dbt, Snowflake, Dagster, Python, dbt\_expectations (Great Expectation), SQL, ELT*

* Vollständige Modern Data Stack ELT Pipeline mit Dimensional Modeling Best Practices über Staging-, Core- und Mart-Layer mit dbt auf Snowflake entwickelt.
* SCD Type 2 Snapshots mit Timestamp-basierter Versionierung für historisches Change Tracking implementiert; Warehouse-Effizienz durch Incremental Fact Models und Surrogate Keys verbessert – validiert durch Dagster Scheduling und dbt\_expectations Checks für Stakeholder Reporting SLAs.

**End-To-End Cloud Data Analytics Pipeline – NYC Taxi 2025.** *Tools: Python, Apache Airflow, Airbyte, dbt, BigQuery, GCP, Docker, Terraform, CI/CD, SQL, Claude CLI (VS Code)*

* Produktionsreife ELT Pipeline entwickelt – NYC Taxi Trip Records (2025) via Airbyte in Google BigQuery geladen, End-to-End mit Apache Airflow DAGs in einer Dockerisierten Umgebung orchestriert; Pipeline-Architektur, dbt Mart Layer Modellierung und KPI-Auswertungen (Trip Volumes, Route Performance, Zahlungsanalyse, Demand Forecasting) mit Claude Code in VS Code als KI-gestütztem Entwicklungswerkzeug umgesetzt.
* GCP-Infrastruktur (BigQuery, IAM) via Terraform (IaC) bereitgestellt; Datenqualität durch dbt Test Suites und automatisiertes CI/CD via GitHub Actions bei jedem Pull Request sichergestellt.

**RAG PDF Query System. *Tools*:** *Python, LangChain, OpenAI Embeddings, FAISS, PyPDF2, TikToken, Google Colab*

* End-to-End RAG Pipeline entwickelt – PDF-Dokumente via PyPDF2 eingelesen, Rohtexte mit CharacterTextSplitter segmentiert und OpenAI Embeddings in einen lokalen FAISS Vektorindex geladen für semantische Ähnlichkeitssuche über dichte akademische und kommerzielle Dokumente.
* LangChain Stuff-Document-QA-Chain für dynamische Top-K-Kontextabfrage und präzise LLM-Antwortgenerierung implementiert; API-Credentials via getpass und Google Colab Secrets gesichert mit vollständiger Dokumentation in reproduzierbaren Jupyter Notebooks.

**TECHNISCHE FÄHIGKEITEN**

**Programmier- & Abfragesprachen:** Python, SQL, Advanced SQL (CTEs, Window Functions, Joins), Spark SQL, PySpark, DAX, Power Query (M), Jinja

**Data Engineering & Transformation:** dbt, Apache Airflow, Dagster, Airbyte, ETL/ELT, Incremental Modeling, SCD Type 2, Dimensional Modeling, Data Modelling, Star Schema, Medallion Architecture

**Cloud, Warehousing & Plattformen:** Snowflake, Microsoft, Azure, Microsoft Fabric, Azure Databricks, Delta Lake, ADLS Gen2, Azure Data Factory, Azure Key Vault, Unity Catalog, PostgreSQL, AWS: S3, IAM, EC2, Google BigQuery, GCP, Terraform (IaC), Docker

**Datenqualität, Governance & CI/CD:** Soda Core, dbt Tests, GitHub Actions, GitLab, RBAC, Data Governance, Data Lineage, Data Catalogue, Monitoring & Alerting

**Streaming & Verteilte Systeme:** Apache Kafka, Redis, PySpark

**BI & Visualisierung:** Power BI, Apache Superset, Looker Studio, Plotly, Matplotlib, Seaborn, Microsoft Excel, Tableau (familiar)

**KI & Web-Extraktion:** Retrieval-Augmented Generation (RAG), LangChain, LangGraph, BeautifulSoup, Requests, REST APIs, JSON/HTML/PDF parsing
