import os
import datetime
from os import makedirs


def save_to_file(text: str):
    os.makedirs("transcribes", exist_ok=True)
    now = datetime.datetime.now()
    with open(f"transcribes/{now.strftime('%Y%m%d')}.txt", "w") as f:
        f.write(text)