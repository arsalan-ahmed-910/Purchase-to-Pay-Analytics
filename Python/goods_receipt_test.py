# Run after prepare_cases.py: tests receipt timing and quantity changes
import pandas as pd
c = pd.read_csv('/content/drive/MyDrive/bpi2019_cases_v2.csv')
f = c[c['purchase_type'].str.contains('before', case=False, na=False)]

for name, g in f.groupby('blocked'):
    print('\nblocked =', name, ' cases =', len(g))
    print('median days PO to goods receipt:', round(g['po_to_gr'].median(), 1))
    print('median days goods receipt to invoice:', round(g['gr_to_ir'].median(), 1))
    both = g['gr_to_ir'].dropna()
    print('% invoice before goods receipt:', round((both < 0).mean() * 100, 1))
    print('% missing either date:', round(g['gr_to_ir'].isna().mean() * 100, 1))

d = f.dropna(subset=['gr_to_ir']).copy()
d['invoice_first'] = d['gr_to_ir'] < 0
print(d.groupby('spend_area')['invoice_first'].agg(['size', 'mean']).sort_values('size', ascending=False).head(8))
print(d.groupby(['qty_changed', 'blocked']).size().unstack())
