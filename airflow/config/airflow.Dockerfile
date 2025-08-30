FROM python:3.13

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY airflow/dags /opt/airflow/dags
COPY airflow/dags/tasks /opt/airflow/dags/tasks
COPY airflow/config /opt/airflow/config
COPY airflow/plugins /opt/airflow/plugins