import os
import datetime
from os import makedirs


def create_file(text: str):
    os.makedirs("transcribes", exist_ok=True)
    now = datetime.datetime.now()
    with open(f"transcribes/{now.strftime('%Y%m%d')}.txt", "w") as f:
        f.write(text)


def update_file(text: str):
    os.makedirs("live_records", exist_ok=True)
    now = datetime.datetime.now()
    with open(f"live_records/{now.strftime('%Y%m%d')}.txt", "a") as f:
        f.write(text)
