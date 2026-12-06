from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="hello_k8s",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
) as dag:
    BashOperator(task_id="hello", bash_command="echo hello from $(hostname)")