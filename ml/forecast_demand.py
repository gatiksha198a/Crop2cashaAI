"""Prophet demand forecaster; emits monthly API-ready JSON."""
def forecast(csv_path='data/demand_history.csv', periods=12):
    import pandas as pd
    from prophet import Prophet
    df=pd.read_csv(csv_path).rename(columns={'date':'ds','demand':'y'}); model=Prophet(yearly_seasonality=True); model.fit(df)
    future=model.make_future_dataframe(periods=periods,freq='MS'); return model.predict(future)[['ds','yhat','yhat_lower','yhat_upper']].tail(periods).to_dict('records')

if __name__=='__main__': print(forecast())
