import requests
import pandas as  pd


def data_fetch_api():
    url='http://fakestoreapi.com/products'
    res=requests.get(url)
    res1=res.json()
    df=pd.DataFrame(res1)
    df['rating_rate']=df['rating'].map(lambda x:x['rate'])
    df['rating_count']=df['rating'].map(lambda x:x['count'])
    df=df[['id','title','price','category','rating_rate','rating_count']]
    return df
