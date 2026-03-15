# Airflow Data Pipeline — Online Retail

An end-to-end orchestrated data pipeline built with Apache Airflow that automates the movement and transformation of online retail data across PostgreSQL, AWS S3, Glue, and Athena.

## Pipeline Architecture
```
PostgreSQL (dbt star schema)
        ↓
Extract data (Python)
        ↓
Upload to AWS S3 (boto3)
        ↓
AWS Glue Crawler (auto-detect schema)
        ↓
Glue Data Catalog (table definitions)
        ↓
Amazon Athena (SQL queries on S3)
```

## DAG Overview

**DAG ID:** `online_retail_pipeline`  
**Schedule:** Daily  
**Orchestration:** Apache Airflow 2.9.3  

### Tasks

| Task | Description |
|------|-------------|
| `extract` | Extracts data from PostgreSQL star schema |
| `upload_to_s3` | Uploads raw CSV to S3 data lake |
| `run_glue_job` | Triggers AWS Glue transformation job |
| `verify_s3` | Verifies processed files landed in S3 |

## Stack

- Apache Airflow 2.9.3
- AWS S3
- AWS Glue + Glue Data Catalog
- Amazon Athena
- Python + boto3
- PostgreSQL + dbt

## Setup

### Prerequisites
- WSL2 (Ubuntu 24.04)
- Python 3.12
- AWS account with S3, Glue, and Athena access

### Installation
```bash
# Create virtual environment
python3 -m venv airflow-env
source airflow-env/bin/activate

# Install Airflow
pip install "apache-airflow==2.9.3" \
  --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-2.9.3/constraints-3.12.txt"

# Initialise database
export AIRFLOW_HOME=~/airflow-project/airflow
airflow db init

# Create admin user
airflow users create \
    --username admin \
    --firstname Sumaiya \
    --lastname Mahmud \
    --role Admin \
    --email sumaiya@example.com \
    --password admin
```

### Running Airflow
```bash
# Terminal 1 — start webserver
airflow webserver --port 8080

# Terminal 2 — start scheduler
airflow scheduler
```

Then open `http://localhost:8080` and trigger the `online_retail_pipeline` DAG.