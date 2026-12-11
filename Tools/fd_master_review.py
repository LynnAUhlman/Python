/min/envs/sic/bin/python - <<'PY'
import pandas as pd
from pathlib import Path

directory = Path('/data/reports/metrics_infonet')

original = pd.read_excel(
    directory / 'backups/metrics_infonet_master.20261211_125848.xlsx',
    sheet_name='Full Report'
)

current = pd.read_excel(
    directory / 'metrics_infonet_master.xlsx',
    sheet_name='Full Report'
)

original_ids = set(original['ticket_id'])
current_ids = set(current['ticket_id'])

missing = original_ids - current_ids
added = current_ids - original_ids

comparison = original[['ticket_id', 'updated_at']].merge(
    current[['ticket_id', 'updated_at']],
    on='ticket_id',
    suffixes=('_original', '_current')
)

changed = comparison[
    comparison['updated_at_original'] !=
    comparison['updated_at_current']
]

print(f'Original records:             {len(original):,}')
print(f'Current records:              {len(current):,}')
print(f'Original ticket IDs retained: {len(original_ids & current_ids):,}')
print(f'Missing original ticket IDs:  {len(missing):,}')
print(f'New ticket IDs:               {len(added):,}')
print(f'Changed update timestamps:    {len(changed):,}')
print(f'Duplicate ticket IDs:         {current["ticket_id"].duplicated().sum():,}')

created = pd.to_datetime(current['created_at'], errors='coerce')
fy = created.dt.year + (created.dt.month >= 7).astype(int)

print('\nRecords by fiscal year:')
print(fy.value_counts().sort_index().to_string())
PY
