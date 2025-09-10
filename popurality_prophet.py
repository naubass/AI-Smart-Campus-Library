import pandas as pd
import numpy as np
from prophet import Prophet
import pickle
from datetime import datetime

BORROWS_CSV = "borrows.csv"
META_PATH = "book_metadata.pkl"

def compute_popularity():
    borrows = pd.read_csv(BORROWS_CSV, parse_dates=['borrow_date'])
    # total borrows per book
    pop = borrows.groupby('book_id').size().rename("count").reset_index()
    # normalize 0..1
    pop['pop_score'] = (pop['count'] - pop['count'].min()) / (pop['count'].max() - pop['count'].min() + 1e-9)
    return pop[['book_id','pop_score']]

def train_category_prophet(horizon_days=30):
    borrows = pd.read_csv(BORROWS_CSV, parse_dates=['borrow_date'])
    
    with open(META_PATH, 'rb') as f:
        books = pickle.load(f)
    
    # convert list of dict to DataFrame jika perlu
    if isinstance(books, list):
        books = pd.DataFrame(books)

    merged = borrows.merge(books[['book_id','category']], on='book_id', how='left')

    category_trends = {}
    for cat, g in merged.groupby('category'):
        daily = g.groupby(g['borrow_date'].dt.date).size().reset_index(name='y')
        daily.rename(columns={'borrow_date':'ds'}, inplace=True)
        daily['ds'] = pd.to_datetime(daily['ds'])
        # ensure daily freq
        daily = daily.set_index('ds').asfreq('D', fill_value=0).reset_index()
        m = Prophet(yearly_seasonality=False, weekly_seasonality=True, daily_seasonality=False)
        m.fit(daily)
        future = m.make_future_dataframe(periods=horizon_days)
        fcst = m.predict(future)
        # compute percent change between last historical avg and forecast avg (next horizon)
        hist_mean = fcst[fcst['ds'] <= daily['ds'].max()]['yhat'][-30:].mean() if len(daily)>30 else fcst[fcst['ds'] <= daily['ds'].max()]['yhat'].mean()
        future_mean = fcst[fcst['ds'] > daily['ds'].max()]['yhat'].mean()
        # boost factor: positive if future_mean > hist_mean
        boost = max(0.0, (future_mean - hist_mean) / (hist_mean + 1e-9))
        category_trends[cat] = float(boost)
    return category_trends

if __name__ == "__main__":
    pop = compute_popularity()
    print("pop sample:", pop.head())
    cat_boost = train_category_prophet(30)
    print("category boosts:", cat_boost)
    # you can pickle results for use in recommender
    with open("popularity.pkl","wb") as f:
        pickle.dump(pop, f)
    with open("category_boost.pkl","wb") as f:
        pickle.dump(cat_boost, f)
