# Run in Google Colab: turns the event log into one row per purchase case
from google.colab import drive
import pandas as pd
drive.mount('/content/drive')
folder = '/content/drive/MyDrive/'

cols = ['case:concept:name', 'concept:name', 'time:timestamp',
        'case:Spend area text', 'case:Item Category']
df = pd.read_csv(folder + 'bpi2019_full.csv', usecols=cols)
df = df.rename(columns={'case:concept:name': 'case', 'concept:name': 'act',
    'time:timestamp': 'time', 'case:Spend area text': 'spend_area',
    'case:Item Category': 'purchase_type'})
df['time'] = pd.to_datetime(df['time'], utc=True, format='mixed', errors='coerce')

g = df.groupby('case')
c = g.agg(spend_area=('spend_area', 'first'),
          purchase_type=('purchase_type', 'first'),
          start=('time', 'min'), end=('time', 'max'))
c['duration_days'] = (c['end'] - c['start']).dt.total_seconds() / 86400

n = pd.crosstab(df['case'], df['act'])
def count(name):
    return n[name] if name in n else pd.Series(0, index=n.index)

c['blocked'] = ((count('Set Payment Block') + count('Remove Payment Block')) > 0).astype(int)
c['qty_changed'] = (count('Change Quantity') > 0).astype(int)
c['repeat_gr'] = (count('Record Goods Receipt') > 1).astype(int)

first = df.groupby(['case', 'act'])['time'].min().unstack()
def gap(a, b):
    return (first[b] - first[a]).dt.total_seconds() / 86400

c['po_to_gr'] = gap('Create Purchase Order Item', 'Record Goods Receipt')
c['gr_to_ir'] = gap('Record Goods Receipt', 'Record Invoice Receipt')
c['ir_to_clear'] = gap('Record Invoice Receipt', 'Clear Invoice')

created = first['Create Purchase Order Item'].fillna(c['start'])
c['month'] = created.dt.strftime('%b')
c['month_no'] = created.dt.month
c['year'] = created.dt.year

c.drop(columns=['start', 'end']).reset_index().to_csv(folder + 'bpi2019_cases_v2.csv', index=False)
print(len(c), c['blocked'].sum(), c['blocked'].mean())
