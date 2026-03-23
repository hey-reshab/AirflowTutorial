from airflow.sdk import dag, task
from pendulum import datetime, duration
from airflow.timetables.trigger import DeltaTriggerTimetable


@dag(
    dag_id = "delta_scheduled_dag",
    start_date= datetime(year=2026, month=3, day = 5, tz='Asia/Kolkata'),
    schedule= DeltaTriggerTimetable(duration(days=3)),
    end_date= datetime(year=2026, month=3, day = 11, tz='Asia/Kolkata'),
    is_paused_upon_creation=False,
    catchup=True
)

def delta_scheduled_dag():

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

delta_scheduled_dag()