from Config.db import get_connection

class BookingDAO:

    def insert(self, hotel_booking):
        connection = get_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO hotel_booking
        (name, arrival_date_year, country, email, phone)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (
            hotel_booking.name,
            hotel_booking.date_year,
            hotel_booking.country,
            hotel_booking.email,
            hotel_booking.phone
        ))

        connection.commit()
        cursor.close()
        connection.close()