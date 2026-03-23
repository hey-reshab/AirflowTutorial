from airflow.sdk import dag, task
from pendulum import datetime
from airflow.timetables.trigger import CronTriggerTimetable

@dag(
    dag_id = "cron_scheduled_dag",
    start_date= datetime(year=2026, month=3, day = 5, tz='Asia/Kolkata'),
    schedule= CronTriggerTimetable("0 16 * * MON-FRI",timezone='Asia/Kolkata'),
    end_date= datetime(year=2026, month=3, day = 11, tz='Asia/Kolkata'),
    is_paused_upon_creation=False,
    catchup=True
)

def cron_scheduled_dag():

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

cron_scheduled_dag()