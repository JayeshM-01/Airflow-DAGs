from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="elt_practice",
    start_date=datetime(2026, 11, 1),
    schedule=None,
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(seconds=10)},
) as dag:

    extract = BashOperator(task_id="extract", bash_command="echo 'extracting to S3'")
    load = BashOperator(task_id="load", bash_command="echo 'loading to Snowflake'")
    transform = BashOperator(task_id="transform", bash_command="echo 'transforming in Snowflake'")

    extract >> load >> transform
