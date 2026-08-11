import smtplib
from email.mime.text import MIMEText
from db import get_engine
from sqlalchemy import text


SENDER_EMAIL = "vatstrapti@gmail.com"
APP_PASSWORD = "lgynyykbxshnqwcp"
RECEIVER_EMAIL = "traptivats813@gmail.com"


def send_email(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
        server.quit()
        print("✅ Email Sent")

    except Exception as e:
        print("❌ Email Error:", e)


def update_price_history():
    engine = get_engine()
    conn = engine.connect()

    products = conn.execute(
        text("select id,price from products")
    ).fetchall()

    for product in products:
        p_id = product[0]
        p_price = float(product[1])

        last_record = conn.execute(
            text(
                f"select price from price_history "
                f"where product_id={p_id} "
                f"order by checked_at desc limit 1"
            )
        ).fetchone()

        if last_record is None:
            print(f"First Entry for product id={p_id}")

            conn.execute(
                text(
                    "insert into price_history(product_id,price) "
                    "values (:p_id,:price)"
                ),
                {
                    "p_id": p_id,
                    "price": p_price
                }
            )

        elif p_price == float(last_record[0]):
            print(
                f"No Change in product with id number:{p_id}"
            )

        else:
            pid = p_id
            pr = p_price
            pr_h = float(last_record[0])
            per = (pr - pr_h) / pr_h * 100

            send_email(
                "ALERT: PRICE CHANGED",
                f"""Price Changed for the product
                product id={pid}
                current price={pr}
                last price={pr_h}
                price percentage changed={per:.2f}%"""
            )

            conn.execute(
                text(
                    "insert into price_history(product_id,price) "
                    "values (:p_id,:price)"
                ),
                {
                    "p_id": p_id,
                    "price": p_price
                }
            )

        conn.commit()

    conn.close()
