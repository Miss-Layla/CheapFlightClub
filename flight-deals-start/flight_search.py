import os
import logging
from typing import Optional, Dict, Any
from datetime import datetime
import requests
from requests import RequestException
from dotenv import load_dotenv

load_dotenv()

IATA_ENDPOINT = "https://test.api.amadeus.com/v1/reference-data/locations/cities"
FLIGHT_ENDPOINT = "https://test.api.amadeus.com/v2/shopping/flight-offers"
TOKEN_ENDPOINT = "https://test.api.amadeus.com/v1/security/oauth2/token"


class FlightSearch:
    """Wrapper around Amadeus API for IATA lookups and flight searches."""

    def __init__(self) -> None:
        self._logger = logging.getLogger("flight_deals")
        self._api_key: str = os.environ["AMA_API_KEY"]
        self._api_secret: str = os.environ["AMA_SECRET"]
        self._token: str = self._get_new_token()

    def _get_new_token(self) -> str:
        """Retrieve new access token from Amadeus."""
        header = {"Content-Type": "application/x-www-form-urlencoded"}
        body = {
            "grant_type": "client_credentials",
            "client_id": self._api_key,
            "client_secret": self._api_secret,
        }
        try:
            response = requests.post(url=TOKEN_ENDPOINT, headers=header, data=body, timeout=15)
            response.raise_for_status()
            data = response.json()
            self._logger.info(f"Got new Amadeus token (expires_in={data.get('expires_in')})")
            return data["access_token"]
        except RequestException as exc:
            self._logger.error(f"Failed to obtain Amadeus token: {exc}")
            raise

    def get_destination_code(self, city_name: str) -> str:
        """Fetch IATA airport code for a given city."""
        headers = {"Authorization": f"Bearer {self._token}"}
        query = {"keyword": city_name, "max": "2", "include": "AIRPORTS"}
        response = requests.get(url=IATA_ENDPOINT, headers=headers, params=query, timeout=20)
        self._logger.debug(f"IATA search '{city_name}' status={response.status_code}")
        try:
            code = response.json()["data"][0]["iataCode"]
        except IndexError:
            self._logger.warning(f"No airport code found for {city_name} (IndexError).")
            return "N/A"
        except KeyError:
            self._logger.warning(f"No airport code found for {city_name} (KeyError).")
            return "Not Found"
        return code

    def check_flights(
        self,
        origin_city_code: str,
        destination_city_code: str,
        from_time: datetime,
        to_time: datetime,
        is_direct: bool = True,
    ) -> Optional[Dict[str, Any]]:
        """Search flight offers from Amadeus."""
        headers = {"Authorization": f"Bearer {self._token}"}
        query = {
            "originLocationCode": origin_city_code,
            "destinationLocationCode": destination_city_code,
            "departureDate": from_time.strftime("%Y-%m-%d"),
            "returnDate": to_time.strftime("%Y-%m-%d"),
            "adults": 1,
            "nonStop": "true" if is_direct else "false",
            "currencyCode": "GBP",
            "max": "10",
        }
        try:
            response = requests.get(url=FLIGHT_ENDPOINT, headers=headers, params=query, timeout=30)
        except RequestException as exc:
            self._logger.error(f"Flight search request failed: {exc}")
            return None

        if response.status_code != 200:
            self._logger.warning(
                "Flight search problem: status=%s body=%s",
                response.status_code,
                response.text[:500],
            )
            return None

        return response.json()










