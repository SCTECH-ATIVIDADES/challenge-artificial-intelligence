import pandas as pd
import pytest

from booking import data


@pytest.fixture
def sample_df():
    """Amostra pequena e determinística com colunas reais do dataset."""
    return pd.DataFrame(
        {
            "hotel": ["City Hotel", "Resort Hotel", "City Hotel", "Resort Hotel",
                      "City Hotel", "City Hotel", "Resort Hotel", "City Hotel",
                      "Resort Hotel", "City Hotel", "City Hotel", "Resort Hotel"],
            "is_canceled": [0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0],
            "lead_time": [45, 90, 200, 15, 300, 60, 500, 20, 800, 120, 30, 700],
            "arrival_date_year": [2016, 2016, 2016, 2016, 2016, 2016, 2016, 2016, 2016, 2016, 2016, 2016],
            "arrival_date_month": ["July", "July", "August", "July", "August",
                                   "July", "July", "August", "July", "August",
                                   "July", "August"],
            "arrival_date_week_number": [28, 28, 31, 28, 31, 28, 29, 31, 28, 31, 28, 31],
            "arrival_date_day_of_month": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
            "stays_in_weekend_nights": [0, 2, 0, 1, 2, 0, 1, 2, 0, 1, 0, 2],
            "stays_in_week_nights": [2, 3, 4, 1, 5, 2, 3, 4, 1, 5, 2, 3],
            "adults": [2, 1, 2, 2, 1, 2, 2, 1, 2, 2, 1, 2],
            "children": [0, 1, pd.NA, 0, 2, 0, 1, 0, 0, pd.NA, 0, 2],
            "babies": [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
            "meal": ["BB", "HB", "BB", "FB", "BB", "HB", "BB", "FB", "BB", "BB", "HB", "BB"],
            "country": ["PRT", "GBR", "PRT", pd.NA, "ESP", "FRA", "PRT", "GBR", "ESP", "PRT", "FRA", "ESP"],
            "market_segment": ["Direct", "Online TA", "Direct", "Online TA",
                               "Corporate", "Online TA", "Direct", "Online TA",
                               "Direct", "Online TA", "Direct", "Corporate"],
            "distribution_channel": ["Direct", "TA/TO", "Direct", "TA/TO",
                                     "Direct", "TA/TO", "Direct", "TA/TO",
                                     "Direct", "TA/TO", "Direct", "TA/TO"],
            "is_repeated_guest": [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
            "previous_cancellations": [0, 0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 0],
            "previous_bookings_not_canceled": [0, 0, 0, 0, 2, 0, 1, 0, 0, 0, 0, 1],
            "reserved_room_type": ["A", "D", "A", "E", "C", "A", "A", "D", "E", "A", "D", "C"],
            "assigned_room_type": ["A", "D", "A", "E", "C", "A", "A", "D", "E", "A", "D", "C"],
            "booking_changes": [0, 3, 0, 0, 1, 0, 0, 2, 0, 1, 0, 0],
            "deposit_type": ["No Deposit", "No Deposit", "No Deposit", "Non Refund",
                             "No Deposit", "No Deposit", "Non Refund", "No Deposit",
                             "No Deposit", "No Deposit", "No Deposit", "Non Refund"],
            "agent": [9, 240, 0, pd.NA, 240, 250, 0, 240, 15, 250, 240, pd.NA],
            "company": [pd.NA, pd.NA, 42, pd.NA, pd.NA, pd.NA, pd.NA, 42, pd.NA, pd.NA, pd.NA, pd.NA],
            "days_in_waiting_list": [0, 0, 0, 0, 0, 0, 10, 0, 0, 0, 0, 0],
            "customer_type": ["Transient", "Transient", "Transient-Party", "Contract",
                              "Transient", "Transient", "Transient", "Transient-Party",
                              "Contract", "Transient", "Transient", "Transient"],
            "adr": [105.5, 82.0, 0.0, 120.0, 150.5, 95.0, 240.0, 78.0, 980.0, 130.0, 88.0, 200.0],
            "required_car_parking_spaces": [0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0],
            "total_of_special_requests": [0, 2, 0, 1, 0, 1, 0, 0, 2, 0, 1, 0],
            "reservation_status": ["Check-Out", "Canceled", "Check-Out", "Canceled",
                                   "Check-Out", "Canceled", "Canceled", "Check-Out",
                                   "Canceled", "Check-Out", "Canceled", "Check-Out"],
            "reservation_status_date": ["2016-07-02", "2016-07-03", "2016-08-04",
                                        "2016-07-05", "2016-08-06", "2016-07-07",
                                        "2016-07-08", "2016-08-09", "2016-07-10",
                                        "2016-08-11", "2016-07-12", "2016-08-13"],
        }
    )


@pytest.fixture
def sample_df_clean(sample_df):
    """Amostra tratada como saída de US1 (contém colunas derivadas)."""
    return data.convert_types(data.treat_nulls(sample_df))