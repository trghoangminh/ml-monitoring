import mlflow
import logging
logging.basicConfig(level=logging.DEBUG)
mlflow.set_tracking_uri('http://127.0.0.1:5001')
print("set URI done")
print(mlflow.get_tracking_uri())
try:
    mlflow.set_experiment("wine_quality_experiment")
except Exception as e:
    print(e)
print("Set experiment done")
