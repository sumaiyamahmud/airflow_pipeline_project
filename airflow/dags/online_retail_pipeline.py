from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def extract():
    print("Step 1: Extracting data from PostgreSQL")

def upload_to_s3():
    print("Step 2: Uploading raw CSV to S3")

def run_glue_job():
    print("Step 3: Running Glue transformation job")

def verify_s3():
    print("Step 4: Verifying files in S3")

with DAG(
    dag_id="online_retail_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    t1 = PythonOperator(task_id="extract", python_callable=extract)
    t2 = PythonOperator(task_id="upload_to_s3", python_callable=upload_to_s3)
    t3 = PythonOperator(task_id="run_glue_job", python_callable=run_glue_job)
    t4 = PythonOperator(task_id="verify_s3", python_callable=verify_s3)

    t1 >> t2 >> t3 >> t4
