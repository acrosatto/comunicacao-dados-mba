import os; os.chdir('analise/caio')
import numpy as np, pandas as pd, matplotlib.pyplot as plt
h = pd.read_csv('../../dados/hotel_bookings.csv')
h['arr'] = pd.to_datetime(h.arrival_date_year.astype(str) + '-' + h.arrival_date_month + '-' + h.arrival_date_day_of_month.astype(str), format='%Y-%B-%d')
h['res'] = h.arr - pd.to_timedelta(h.lead_time, unit='D')
h['n'] = h.stays_in_weekend_nights + h.stays_in_week_nights
h['V'] = h.adr.clip(lower=0) * h.n
noites = h.loc[h.index.repeat(h.n)].copy()
noites['noite'] = noites.arr + pd.to_timedelta(noites.groupby(level=0).cumcount(), unit='D')
oc = noites[noites.is_canceled == 0].groupby(['hotel', 'noite']).size()
cap = oc[(oc.index.get_level_values(1) >= '2015-08-01') & (oc.index.get_level_values(1) < '2017-01-01')].groupby(level=0).max()
canc = noites[(noites.deposit_type == 'No Deposit') & (noites.is_canceled == 1)]
k = canc.groupby(['hotel', 'noite']).size()
vagos = (cap.reindex(k.index.get_level_values(0)).values - oc.reindex(k.index, fill_value=0)).clip(lower=0)
f = np.minimum(k, vagos) / k
canc = canc.assign(perda=canc.adr.clip(lower=0) * f.reindex(pd.MultiIndex.from_arrays([canc.hotel, canc.noite])).values)
h['perda'] = canc.groupby(level=0).perda.sum().reindex(h.index).fillna(0)
r = h[(h.deposit_type == 'No Deposit') & (h.n > 0) & h.res.between('2016-01-01', '2016-12-31') & h.arr.between('2016-01-01', '2016-12-31')].copy()
r['safra'], r['chegada'] = r.res.dt.month, r.arr.dt.month
print('capacidade:', cap.to_dict(), '| reservas:', len(r), '| cancelamento:', round(r.is_canceled.mean(), 4), '| perda possível:', round(r.perda.sum()))
t=h[(h.deposit_type=='No Deposit')&(h.n>0)&h.arr.between('2015-09-01','2017-08-31')&(h.is_canceled==1)]
g=t.groupby([t.hotel,t.arr.dt.to_period('Q')]).agg(cancelado=('V','sum'),perda=('perda','sum'))
print((g/1000).round(0).to_string())
x=t[(t.hotel=='City Hotel')&(t.arr<'2016-01-01')]
print('City set-dez 2015: perda', round(x.perda.sum()), 'de', round(t.perda.sum()), '=', round(x.perda.sum()/t.perda.sum(),3), '| cancelado', round(x.V.sum()))
