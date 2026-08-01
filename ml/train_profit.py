"""Select the best validated profit regressor and persist it."""
def train(csv_path='data/profit_training.csv'):
    from pathlib import Path
    import joblib, pandas as pd
    from sklearn.compose import ColumnTransformer
    from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
    from sklearn.metrics import mean_absolute_error
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import OneHotEncoder
    df=pd.read_csv(csv_path); X=df[['waste_type','quantity_kg','state','demand_index']]; y=df['profit']; X1,X2,y1,y2=train_test_split(X,y,test_size=.2,random_state=42)
    prep=ColumnTransformer([('cat',OneHotEncoder(handle_unknown='ignore'),['waste_type','state'])],remainder='passthrough')
    models=[RandomForestRegressor(n_estimators=250,random_state=42),GradientBoostingRegressor(random_state=42)]; scored=[]
    for model in models:
        pipe=make_pipeline(prep,model); pipe.fit(X1,y1); scored.append((mean_absolute_error(y2,pipe.predict(X2)),pipe))
    best=min(scored,key=lambda x:x[0]); Path('models').mkdir(exist_ok=True); joblib.dump(best[1],'models/profit_model.joblib'); print({'MAE':best[0]})

if __name__=='__main__': train()
