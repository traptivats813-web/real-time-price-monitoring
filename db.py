from sqlalchemy import create_engine, text


def get_engine():
    con = create_engine('mysql+pymysql://root:1234@localhost/price_monitor')
    return con

