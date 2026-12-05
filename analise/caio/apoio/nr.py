import pandas as pd
h = pd.read_csv('dados/hotel_bookings.csv')
h['NR'] = h.deposit_type == 'Non Refund'
nr = h[h.NR]
print('tipos:'); print(h.groupby('deposit_type').is_canceled.agg(['size', 'mean']).to_string())
def t(col, top=8):
    a = pd.DataFrame({'nr_reservas': nr[col].value_counts(), 'nr_parte': nr[col].value_counts(normalize=True), 'nr_cancel': nr.groupby(col).is_canceled.mean(), 'parte_no_total': h[col].value_counts(normalize=True)}).sort_values('nr_reservas', ascending=False).head(top)
    print('\n' + col); print(a.round(3).to_string())
for c in ['hotel', 'market_segment', 'distribution_channel', 'customer_type', 'country', 'agent', 'arrival_date_year', 'reservation_status', 'total_of_special_requests']: t(c)
print('\nlead_time NR vs resto:', nr.lead_time.median(), h[~h.NR].lead_time.median())
print('adr mediana NR vs resto:', nr.adr.median(), h[~h.NR].adr.median())
print('linhas NR que são cópia idêntica de outra:', round(nr.duplicated(keep=False).mean(), 3), '| no resto:', round(h[~h.NR].duplicated(keep=False).mean(), 3))
g = nr.groupby(['arrival_date_year', 'arrival_date_month', 'arrival_date_day_of_month', 'hotel', 'agent', 'lead_time']).size()
print('NR em grupos de 10+ linhas com mesma chegada, hotel, agente e antecedência:', round(g[g >= 10].sum() / len(nr), 3))
print('não canceladas NR:', (nr.is_canceled == 0).sum())
c = nr[nr.is_canceled == 1]; print('dias entre cancelamento e chegada (mediana):', (pd.to_datetime(c.arrival_date_year.astype(str) + '-' + c.arrival_date_month + '-' + c.arrival_date_day_of_month.astype(str), format='%Y-%B-%d') - pd.to_datetime(c.reservation_status_date)).dt.days.median())
