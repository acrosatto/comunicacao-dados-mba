import pandas as pd, numpy as np
h = pd.read_csv('dados/hotel_bookings.csv')
h = h[h.deposit_type == 'No Deposit']
h['arr'] = pd.to_datetime(h.arrival_date_year.astype(str) + '-' + h.arrival_date_month + '-' + h.arrival_date_day_of_month.astype(str), format='%Y-%B-%d')
h['res'] = h.arr - pd.to_timedelta(h.lead_time, unit='D')
h = h[(h.res >= '2016-01-01') & (h.res <= '2016-12-31') & (h.arr <= '2016-12-31')]
h['safra'] = h.res.dt.month; h['chegada'] = h.arr.dt.month
M = 'jan fev mar abr mai jun jul ago set out nov dez'.split()
taxa = h.pivot_table(index='safra', columns='chegada', values='is_canceled', aggfunc='mean').rename(index=dict(enumerate(M, 1)), columns=dict(enumerate(M, 1)))
n = h.pivot_table(index='safra', columns='chegada', values='is_canceled', aggfunc='size').rename(index=dict(enumerate(M, 1)), columns=dict(enumerate(M, 1)))
pd.set_option('display.width', 250)
print('taxa de cancelamento (%), reservas feitas em 2016 (linha) x mês de chegada em 2016 (coluna)'); print((100 * taxa).round(0).fillna('').to_string())
print('\nreservas'); print(n.fillna(0).astype(int).to_string())
print('\ntotal', len(h), round(h.is_canceled.mean(), 3))
