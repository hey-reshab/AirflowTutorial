from airflow.sdk import dag, task
from pendulum import datetime
from airflow.timetables.events import EventsTimetable

special_dates = EventsTimetable(
    event_dates=[
        datetime(2026, 1, 1),
        datetime(2026, 1, 15),
        datetime(2026, 3, 10),
        datetime(2026, 3, 7)
    ]
)


def special_dates_dag():
    @task.python

    def special_event_task(**kwargs):
        execution_date = kwargs['logical_date']
        print(f'Running task for special event on {execution_date}')
    
    special_event = special_event_task()

special_dates_dag()