import pandas as pd
import requests
from functools import lru_cache


@lru_cache(maxsize=1)
def get_data():
    """Retrieve all data from the OpenFDA API."""
    all_records = []
    limit = 100
    skip = 0

    while True:
        url = f"https://api.fda.gov/drug/shortages.json?limit={limit}&skip={skip}"
        response = requests.get(url).json()
        results = response.get("results", [])

        if not results:
            break

        all_records.extend(results)
        # skip the previously obtained results in next query
        skip += limit

    print(f"Total records fetched: {len(all_records)}")
    return pd.json_normalize(all_records, sep="_")
