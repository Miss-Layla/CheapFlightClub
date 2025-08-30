import time
import logging
from typing import List, Dict, Any
from datetime import datetime, timedelta
from data_manager import DataManager
from flight_search import FlightSearch
from flight_data import find_cheapest_flight
from notification_manager import NotificationManager  # ggf. auf "notification" ändern

LOGGER_NAME = "flight_deals"
RATE_LIMIT_SEC = 2
ORIGIN_CITY_IATA = "ZRH"


def setup_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def main() -> int:
    print("⚠️ RUNNING IN TEST MODE – Overrides activated")
    logger = logging.getLogger(LOGGER_NAME)
    data_manager = DataManager()
    sheet_data: List[Dict[str, Any]] = data_manager.get_destination_data()
    flight_search = FlightSearch()
    notification_manager = NotificationManager()

    # ==================== Update the Airport Codes in Google Sheet ====================
    for row in sheet_data:
        if row.get("iataCode", "") == "":
            row["iataCode"] = flight_search.get_destination_code(row["city"])
            time.sleep(RATE_LIMIT_SEC)
    logger.debug("Sheet data updated with IATA codes.")

    data_manager.destination_data = sheet_data
    data_manager.update_destination_codes()

    # ==================== Retrieve your customer emails ====================
    customer_data = data_manager.get_customer_emails()
    customer_email_list: List[str] = [row["whatIsYourEmailAddress?"] for row in customer_data]

    # ==================== Search for direct flights ====================
    now = datetime.now()
    tomorrow = now + timedelta(days=1)
    six_month_from_today = now + timedelta(days=(6 * 30))

    for destination in sheet_data:
        city = destination["city"]
        logger.info(f"Getting direct flights for {city}...")
        flights = flight_search.check_flights(
            ORIGIN_CITY_IATA,
            destination["iataCode"],
            from_time=tomorrow,
            to_time=six_month_from_today,
        )

        cheapest_flight = find_cheapest_flight(flights)
        logger.info(f"{city}: £{cheapest_flight.price}")
        time.sleep(RATE_LIMIT_SEC)

        # ==================== [TEST MODE] Force a fake low price ====================
        test_mode = True
        if test_mode:
            logger.warning("⚠️ TEST MODE ACTIVE – Overriding cheapest_flight.price to trigger notifications.")
            cheapest_flight.price = 1  # Always below any lowestPrice value

        # ==================== Search for indirect flights if N/A ====================
        if cheapest_flight.price == "N/A":
            logger.info(f"No direct flight to {city}. Looking for indirect flights...")
            stopover_flights = flight_search.check_flights(
                ORIGIN_CITY_IATA,
                destination["iataCode"],
                from_time=tomorrow,
                to_time=six_month_from_today,
                is_direct=False,
            )
            cheapest_flight = find_cheapest_flight(stopover_flights)
            logger.info(f"Cheapest indirect flight price is: CHF{cheapest_flight.price}")
            logger.info(f"[TEST DEBUG] lowestPrice in Sheet: {destination['lowestPrice']}")
            logger.info(f"[TEST DEBUG] cheapest_flight.price: {cheapest_flight.price}")

        # ==================== Send Notifications ====================
        if cheapest_flight.price != "N/A" and cheapest_flight.price < destination["lowestPrice"]:
            if cheapest_flight.stops == 0:
                message = (
                    f"Low price alert! Only CHF {cheapest_flight.price} to fly direct "
                    f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
                    f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}."
                )
            else:
                message = (
                    f"Low price alert! Only GBP {cheapest_flight.price} to fly "
                    f"from {cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
                    f"with {cheapest_flight.stops} stop(s) "
                    f"departing on {cheapest_flight.out_date} and returning on {cheapest_flight.return_date}."
                )

            logger.info(f"Lower price flight found to {city}. Sending notifications...")
            # notification_manager.send_sms(message_body=message)
            notification_manager.send_whatsapp(message_body=message)
            notification_manager.send_emails(email_list=customer_email_list, email_body=message)

    return 0


if __name__ == "__main__":
    setup_logging()
    raise SystemExit(main())