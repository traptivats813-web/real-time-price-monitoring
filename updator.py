import pandas as pd
from sqlalchemy import text

def data_store(engine,df):
    conn=engine.connect()
    for i,r in df.iterrows():
        conn.execute(text("""insert into products(id,title,price,category,rating_rate,rating_count) 
         values(:id,:title,:price,:category,:rating_rate,:rating_count) on duplicate key update title=values(title),price=values(price),
         category=values(category),rating_rate=values(rating_rate),rating_count=values(rating_count)"""),{'id':r['id'],
          'title':r['title'],'price':float(r['price']),'category':r['category'],'rating_rate':float(r['rating_rate']),
          'rating_count':int(r['rating_count'])})
    conn.commit()
    
