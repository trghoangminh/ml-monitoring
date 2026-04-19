import pandas as pd
from evidently.report import Report
from evidently.metric_preset import DataDriftPreset
import json

ref = pd.DataFrame({'a': [1,2,3], 'b': [1,1,1]})
cur = pd.DataFrame({'a': [10,20,30], 'b': [2,2,2]})

report = Report(metrics=[DataDriftPreset()])
report.run(reference_data=ref, current_data=cur)
res = report.as_dict()
for m in res['metrics']:
    if m['metric'] == 'DatasetDriftMetric':
        print(json.dumps(m['result'], indent=2))
        break
