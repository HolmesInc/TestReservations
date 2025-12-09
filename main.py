"""
TODO:
- run a script using proper command line reader toll without direct call of run() function
- add validation to run() function, checking that file reservations.json exists in a current working directory
"""
from os.path import dirname, abspath
import json
import sys


RESERVATION_STORAGE = 'reshaped.json'


def get_reservations(search_string: str):
    """
    Get reservations according to provided search string, which can be one of placeCode, stateCode or aiaNNHCE.
    Args:
        search_string: str - Search string for reservations (placeCode, stateCode or aiaNNHCE)
    """
    with open(RESERVATION_STORAGE) as f:
        data = json.load(f)

        if search_string in data:
            print(data[search_string])
        
        else:
            print("Reservations are not found.")


def upload_data(reservations: list): 
    """
    Create a data storage with optimized data structure for storein reservations. 
    Args:
        reservations: list - List of reservations, not re-shaped
    Example of reservations
        [
            {
                "placeCode": "26475",
                "stateCode": "OR",
                "aiaName": "Fort McDermitt Indian Reservation (Also NV)",
                "aiaNNHCE": "1210",
                "verified": true
            }
        ]

    Example of re-shaped data storages:
        <SEARCH_MAP>: {
            <placeCode>: [
                {
                    "placeCode": "26475",
                    "stateCode": "OR",
                    "aiaName": "Fort McDermitt Indian Reservation (Also NV)",
                    "aiaNNHCE": "1210",
                    "verified": true
                }
            ],
             <stateCode>: [
                {            
                    "placeCode": "26475",
                    "stateCode": "OR",
                    "aiaName": "Fort McDermitt Indian Reservation (Also NV)",
                    "aiaNNHCE": "1210",
                    "verified": true
                }
            ],
            <aiaNNHCE>: [
                {
                    "placeCode": "26475",
                    "stateCode": "OR",
                    "aiaName": "Fort McDermitt Indian Reservation (Also NV)",
                    "aiaNNHCE": "1210",
                    "verified": true
                }
            ]
        },
       
    """
    SEARCH_MAP: dict = {}
    for reservation in reservations:
        if reservation["placeCode"] in SEARCH_MAP:
            SEARCH_MAP[reservation["placeCode"]].append(reservation)
        else:
            SEARCH_MAP[reservation["placeCode"]] = [reservation]
        
        if reservation["stateCode"] in SEARCH_MAP:
            SEARCH_MAP[reservation["stateCode"]].append(reservation)
        else:
            SEARCH_MAP[reservation["stateCode"]] = [reservation]
        
        if reservation["aiaNNHCE"] in SEARCH_MAP:
            SEARCH_MAP[reservation["aiaNNHCE"]].append(reservation)
        else:
            SEARCH_MAP[reservation["aiaNNHCE"]] = [reservation]

    base_path = dirname(dirname(abspath(__file__)))
    
    with open(RESERVATION_STORAGE, 'w') as f:
        json.dump(SEARCH_MAP, f)

    print("Uppload is finished")


def run():
    """
    Main function to run a script to perform operations over reservation.json file or get reservations
    """
    if len(sys.argv) < 3:
        print(
            "Expected script params: (uppload <path/to/file/filename.json>) OR (get_reservations <search string>). "
            "Please, try again"
        )

    target_operation = sys.argv[1]
    param = sys.argv[2]

    if target_operation == "uppload":
        with open(param) as f:
            data = json.load(f)
            return upload_data(data)
    
    elif target_operation == "get_reservations":
        return get_reservations(param)
    
    else:
        print(
            f"Expected target_operation: uppload OR get_reservations. Received {target_operation}. Please, select "
            f"correct target_operation and try again"
        )

run()
