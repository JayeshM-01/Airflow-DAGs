from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="config_demo",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
) as dag:
    BashOperator(
        task_id="show_config",
        bash_command=(
            'echo "env = {{ var.value.env_name }}" && '
            'echo "api host = {{ conn.my_api.host }}"'
        ),
    )