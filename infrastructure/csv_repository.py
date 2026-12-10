import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent # project_root
DATA_DIR = BASE_DIR / "data" # project_root/data

def save_to_csv(data, columns, start, end, service_type):
    result_df = pd.DataFrame(data, columns = columns)
    print(result_df.head())
    if service_type == "01":
        file_name = 'retail_%s_%s.csv' % (start, end)
    elif service_type == "02":
        file_name = 'wholesale_%s_%s.csv' % (start, end)
    file_path = DATA_DIR / file_name
    result_df.to_csv(file_path, index=False, encoding='cp949')
