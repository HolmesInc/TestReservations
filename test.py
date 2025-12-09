"""
TODO:
- put tests in a separate folder
- use unittests runner
"""

import os.path
from main import get_reservations, upload_data, RESERVATION_STORAGE


def test_run():
    print("Not iomplemented yet")


def test_upload_data():
    """
    Test for upload_data function
    """
    test_data = [
        {
            "placeCode": "14860",
            "stateCode": "SD",
            "aiaName": "Crow Creek Indian Reservation",
            "aiaNNHCE": "0855",
            "verified": True
        },
        {
            "placeCode": "14860",
            "stateCode": "SD",
            "aiaName": "Crow Creek Indian Reservation",
            "aiaNNHCE": "0845",
            "verified": True
        },
        {
            "placeCode": "14860",
            "stateCode": "SD",
            "aiaName": "Crow Creek Indian Reservation",
            "aiaNNHCE": "0815",
            "verified": True
        },
        {
            "placeCode": "35640",
            "stateCode": "SD",
            "aiaName": "Lake Traverse (Sisseton) Indian Reservation",
            "aiaNNHCE": "1860",
            "verified": True
        },
        {
            "placeCode": "15282",
            "stateCode": "OR",
            "aiaName": "Coos,Lower Unqua and Siuslaw Indian Reservation",
            "aiaNNHCE": "0770",
            "verified": True
        },
        {
            "placeCode": "67525",
            "stateCode": "OR",
            "aiaName": "Siletz Indian Reservation",
            "aiaNNHCE": "3795",
            "verified": True
        },
        {
            "placeCode": "30400",
            "stateCode": "OR",
            "aiaName": "Grand Ronde Indian Reservation",
            "aiaNNHCE": "1365",
            "verified": True
        }
    ]

    assert False, os.path.isfile(RESERVATION_STORAGE)
    # upload_data(test_data)


test_upload_data()


