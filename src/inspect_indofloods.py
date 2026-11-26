import pandas as pd

raw = r'data/raw/indofloods'
meta = pd.read_csv(f'{raw}/metadata_indofloods.csv', low_memory=False)
df   = pd.read_csv(f'{raw}/floodevents_indofloods.csv', low_memory=False)
df['GaugeID'] = 'INDOFLOODS-gauge-' + df['EventID'].str.extract(r'INDOFLOODS-gauge-(\d+)-\d+')[0]

mah = meta[meta['Basin'].str.contains('Mahanadi', case=False, na=False)]
mah_events = df[df['GaugeID'].isin(mah['GaugeID'].values)].copy()
mah_events['start'] = pd.to_datetime(mah_events['Start Date'])
mah_events['end']   = pd.to_datetime(mah_events['End Date'])

print('=== Mahanadi stations detailed ===')
for _, row in mah.iterrows():
    g = row['GaugeID']
    ev = mah_events[mah_events['GaugeID']==g]
    print(g + ': ' + str(row['Station']) + ' | River: ' + str(row['River Name/ Tributory/ SubTributory']))
    print('  Lat=' + str(row['Latitude']) + ' Lon=' + str(row['Longitude']) + ' | State=' + str(row['State']))
    print('  Obs: ' + str(row['Start_date']) + ' to ' + str(row['End_date']) + ' | Entries: ' + str(row['Level_Entries']))
    print('  WarnLvl=' + str(row['Warning Level']) + 'm DangerLvl=' + str(row['Danger Level']) + 'm')
    print('  Privacy=' + str(row['Privacy']) + ' Reliability=' + str(row['Reliability']))
    if len(ev) > 0:
        print('  Events: ' + str(len(ev)) + ' | Range: ' + str(ev['start'].min().date()) + ' to ' + str(ev['end'].max().date()))
    else:
        print('  Events: 0')
    print()

print('=== EventID format analysis ===')
sample_ids = df['EventID'].head(10).tolist()
for eid in sample_ids:
    print(' ', eid)

print()
print('=== Full dataset stats ===')
print('Total events:', len(df))
print('Total unique gauges:', df['GaugeID'].nunique())
print('Gauges in metadata:', len(meta))
df['year'] = pd.to_datetime(df['Start Date']).dt.year
print('Overall date range:', pd.to_datetime(df['Start Date']).min().date(), 'to', pd.to_datetime(df['End Date']).max().date())
print()
print('Events per year (last 20 years):')
print(df.groupby('year').size().tail(20).to_string())

print()
print('=== precipitation_variables columns ===')
pv = pd.read_csv(f'{raw}/precipitation_variables_indofloods.csv', low_memory=False)
print('Shape:', pv.shape)
print('Columns:', list(pv.columns))
print('T1d description: Cumulative basin-mean rainfall 1 day before flood event (mm)')
print('Sample for Mahanadi gauges:')
mah_gauge_nums = mah['GaugeID'].str.extract(r'gauge-(\d+)')[0].tolist()
mah_pv_ids = []
for gn in mah_gauge_nums:
    mah_pv_ids.extend(pv[pv['EventID'].str.contains(f'gauge-{gn}-', na=False)]['EventID'].tolist())
mah_pv = pv[pv['EventID'].isin(mah_pv_ids)]
print('Mahanadi rows in precip CSV:', len(mah_pv))
if len(mah_pv) > 0:
    print(mah_pv.head(5).to_string())

print()
print('=== Missing value summary across all files ===')
for fname, fdf in [('floodevents', df), ('metadata', meta), ('precipitation', pv)]:
    total = fdf.size
    missing = fdf.isnull().sum().sum()
    print(f'  {fname}: {missing}/{total} ({100*missing/total:.1f}%) missing')

print()
print('=== Duplicate check ===')
print('Duplicate EventIDs in floodevents:', df['EventID'].duplicated().sum())
print('Duplicate GaugeIDs in metadata:', meta['GaugeID'].duplicated().sum())
