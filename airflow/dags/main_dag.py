from datetime import timedelta
from airflow.decorators import dag
from airflow.operators.python import PythonOperator
from airflow.utils.task_group import TaskGroup
from datetime import datetime

from tasks.bronze_layer_task import bronze_layer_task


default_args = {
    'owner': 'Vitor Augusto',
    'depends_on_past': False,
    'start_date': datetime(2025, 8, 25),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

@dag(
    dag_id='main_dag',
    default_args=default_args,
    description='DAG responsable for ingest data into the layers using medalion architecture',
    schedule='30 16 * * *',
    catchup=False
)
def main_dag():
    api_url = 'https://api.openbrewerydb.org/v1/breweries'
    bronze_table_name = 'bronze_breweries'

    with TaskGroup("group_task_bronze", tooltip="Task used to injest data into the bronze layer") as group_task_bronze:
        PythonOperator(
            task_id='task_bronze',
            python_callable=bronze_layer_task,
            op_args=[api_url, bronze_table_name],
        ),

    group_task_bronze 

main_dag_instance = main_dag()