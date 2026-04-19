from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

# Default arguments for the DAG
default_args = {
    'owner': 'admin',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
with DAG(
    dag_id='example_ml_monitoring_dag',
    default_args=default_args,
    description='A simple DAG to demonstrate automated model retraining or drift analysis',
    schedule_interval=timedelta(days=1),
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=['monitoring', 'mlops'],
) as dag:

    # 1. Example Bash Task: Checking API Health
    check_api_health = BashOperator(
        task_id='check_api_health',
        # In a real scenario, you might ping the API container to check health
        bash_command='echo "Checking Model API Health..." && curl -f http://api:8000/health || echo "API not reachable yet"'
    )

    # 2. Example Python Task: Log a message
    def simulate_drift_check(**kwargs):
        print("Starting simulated drift analysis...")
        print("Connecting to Evidently AI...")
        print("Drift check completed! Everything looks normal.")
        return "No drift detected"

    run_drift_analysis = PythonOperator(
        task_id='run_drift_analysis',
        python_callable=simulate_drift_check,
    )

    # 3. Example Bash Task: Triggering retraining (Simulated)
    # We simulate navigating to the scripts folder and running the training script if needed.
    trigger_retraining_if_needed = BashOperator(
        task_id='trigger_retraining',
        bash_command='echo "No retraining needed at this time. Pipeline finished successfully!"'
    )

    # Set task dependencies
    check_api_health >> run_drift_analysis >> trigger_retraining_if_needed
