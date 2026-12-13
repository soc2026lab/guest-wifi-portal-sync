import os
import time

import requests

BASE_URL = os.environ["PORTAL_BASE_URL"]
TOKEN = os.environ["PORTAL_API_TOKEN"]
PROPERTIES = os.environ["PROPERTY_CODES"].split(",")
INTERVAL = int(os.environ.get("SYNC_INTERVAL_MIN", "15"))


def sync_property(code):
    headers = {"Authorization": "Bearer " + TOKEN}
    reply = requests.post(f"{BASE_URL}/properties/{code}/wifi/sync", headers=headers, timeout=20)
    print(code, reply.status_code)


while True:
    for code in PROPERTIES:
        sync_property(code)
    time.sleep(INTERVAL * 60)
