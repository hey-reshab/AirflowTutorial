from airflow.sdk import dag, task
from pendulum import datetime

@dag(
    dag_id = "scheduled_dag",
    start_date= datetime(year=2026, month=3, day = 9, tz='Asia/Kolkata'),
    schedule="@daily",
    is_paused_upon_creation=False
)

def scheduled_dag():

    @task.python
    def first_task():
        print("this is the first task")

    @task.python
    def second_task():
        print("this is the second task")

    @task.python
    def third_task():
        print("this is the third task. Dag Completed")

    
    first = first_task()
    second = second_task()
    third = third_task()

    first >> second >> third

# instantiating the DAG

scheduled_dag()