import pandas as pd, numpy as np
pd.set_option('display.width', 250)
h = pd.read_csv('dados/hotel_bookings.csv')
h['arr'] = pd.to_datetime(h.arrival_date_year.astype(str) + '-' + h.arrival_date_month + '-' + h.arrival_date_day_of_month.astype(str), format='%Y-%B-%d')
h['res'] = h.arr - pd.to_timedelta(h.lead_time, unit='D')
h['mes'] = h.arr.dt.month; h['ano'] = h.arr.dt.year
h['n'] = h.stays_in_weekend_nights + h.stays_in_week_nights
m = (h.mes >= 7) & (h.ano < 2017)
for hot in ['City Hotel', 'Resort Hotel']:
    x = h[m & (h.hotel == hot)]
    t = x.groupby(['mes', 'ano']).agg(reservas=('n', 'size'), vieram=('is_canceled', lambda v: (v == 0).sum()), cancel=('is_canceled', 'mean'), non_refund=('deposit_type', lambda v: (v == 'Non Refund').mean()), lead_med=('lead_time', 'median'), noites_vieram=('n', lambda v: v[x.loc[v.index, 'is_canceled'] == 0].sum())).unstack('ano')
    print('\n#####', hot); print(t.round(2).to_string())
# reservas por data em que foram feitas: há um começo abrupto?
c = h[h.hotel == 'City Hotel']
print('\nCity: primeira data de reserva', c.res.min().date(), '| reservas feitas por trimestre:'); print(c.groupby(c.res.dt.to_period('Q')).size().loc['2014Q3':'2016Q4'].to_string())
r = h[h.hotel == 'Resort Hotel']
print('\nResort: reservas feitas por trimestre:'); print(r.groupby(r.res.dt.to_period('Q')).size().loc['2014Q3':'2016Q4'].to_string())
# chegadas de ago/2015 e ago/2016 no City por antecedência: falta a parte de reservas antigas?
for a in (2015, 2016):
    x = c[(c.ano == a) & (c.mes == 8)]
    print(a, 'City agosto, reservas por faixa de antecedência:', pd.cut(x.lead_time, [-1, 30, 90, 180, 365, 999]).value_counts().sort_index().to_dict())
