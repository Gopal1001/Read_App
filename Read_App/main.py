import pandas as pd

from Src.model.Booking import Booking
from Src.dao.Booking_dao import BookingDAO

df = pd.read_csv(r"C:\Users\Mintu\Downloads\hotel_booking.csv")

# Convert NaN to None for MySQL
df = df.where(pd.notnull(df), None)

booking_dao = BookingDAO()

for _, row in df.iterrows():

    if pd.isna(row["phone"]):
        phone = None
    else:
        phone = row["phone"]

    if pd.isna(row["country"]):
        country = None
    else:
        country = row["country"]

    booking = Booking(
        name=row["name"],
        email=row["email"],
        country=country,
        phone=phone,
        date_year=row["arrival_date_year"]
    )

    booking_dao.insert(booking)