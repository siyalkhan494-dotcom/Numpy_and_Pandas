# Q10. Groupby UserID; use np.diff on sorted EventTime to get average hours
#      between logins per user.
#
# Pseudocode:
# 1. SET df = df.sort_values(['UserID', 'EventTime'])
# 2. DEFINE FUNCTION avg_gap_hours(group):
# 3.     SET times = group['EventTime'].values.astype('datetime64[m]')
# 4.     SET diffs_minutes = np.diff(times).astype(float)
# 5.     RETURN diffs_minutes.mean() / 60 IF len(diffs_minutes) > 0 ELSE np.nan
# 6. SET result = df.groupby('UserID').apply(avg_gap_hours)
# 7. PRINT result

import numpy as np
import pandas as pd

# CREATE df with 'UserID' and 'EventTime' columns
rng = np.random.default_rng(42)
user_ids = rng.choice(['user1', 'user2', 'user3'], size=30)
base_time = pd.Timestamp('2024-01-01')
event_times = [base_time + pd.Timedelta(minutes=int(m)) for m in rng.integers(0, 10000, size=30)]
df = pd.DataFrame({'UserID': user_ids, 'EventTime': event_times})

df = df.sort_values(['UserID', 'EventTime'])


def avg_gap_hours(group):
    times = group['EventTime'].values.astype('datetime64[m]')
    diffs_minutes = np.diff(times).astype(float)
    return diffs_minutes.mean() / 60 if len(diffs_minutes) > 0 else np.nan


result = df.groupby('UserID').apply(avg_gap_hours, include_groups=False)
print(result)
