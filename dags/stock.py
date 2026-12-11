from airflow.sdk import dag
from pendulum import datetime, duration
from airflow.providers.databricks.operators.databricks import DatabricksRunNowOperator
from airflow.providers.smtp.notifications.smtp import send_smtp_notification


failure_callback = send_smtp_notification(
    to="brahmajimishra861@gmail.com",
    subject="❌ Stock Market Pipeline Failed",
    html_content="""
    <h2>Stock Market Pipeline Failed</h2>
    <p>Please check Airflow Logs.</p>
    """
)

success_callback = send_smtp_notification(
    to="brahmajimishra861@gmail.com",
    subject="✅ Stock Market Pipeline Success",
    html_content="""
    <h2>Stock Market Pipeline Completed Successfully</h2>
    """
)


default_args = {
    "owner": "Brahmaji",
    "depends_on_past": False,
    "retries": 3,
    "retry_delay": duration(minutes=5),
    "execution_timeout": duration(minutes=30),
    "email": ["brahmajimishra861@gmail.com"],
    "email_on_failure": True,
    "email_on_retry": True,
}


@dag(
    dag_id="stock_market_pipeline",
    start_date=datetime(2026, 7, 29, tz="Asia/Kolkata"),
    schedule="*/5 * * * 1-5",
    catchup=False,
    default_args=default_args,
    on_failure_callback=failure_callback,
    on_success_callback=success_callback,
    is_paused_upon_creation=False,
    tags=["Stock Market", "Databricks", "Workflow"],
)
def stock_market_pipeline():

    run_stock_pipeline = DatabricksRunNowOperator(
        task_id="run_stock_pipeline",
        databricks_conn_id="databricks_default",
        job_id=746405270946649
    )

    run_stock_pipeline


stock_market_pipeline()