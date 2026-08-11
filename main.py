from db import get_engine
from fetch import data_fetch_api
from updator import data_store
from alert import update_price_history


if __name__=='__main__':
    df=data_fetch_api()
    engine=get_engine()
    data_store(engine,df)
    update_price_history()
