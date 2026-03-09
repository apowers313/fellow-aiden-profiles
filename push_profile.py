"""Push a profile JSON file to the Fellow Aiden brewer."""

import sys
import os
import json
import logging
from dotenv import load_dotenv
from fellow_aiden import FellowAiden

logging.getLogger("FELLOW-AIDEN").setLevel(logging.WARNING)
load_dotenv()

PROFILE_FIELDS = [
    "profileType", "title", "ratio",
    "bloomEnabled", "bloomRatio", "bloomDuration", "bloomTemperature",
    "ssPulsesEnabled", "ssPulsesNumber", "ssPulsesInterval", "ssPulseTemperatures",
    "batchPulsesEnabled", "batchPulsesNumber", "batchPulsesInterval", "batchPulseTemperatures",
]


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 push_profile.py <profile.json> [--dry-run]")
        sys.exit(1)

    filepath = sys.argv[1]
    dry_run = "--dry-run" in sys.argv

    with open(filepath) as f:
        data = json.load(f)

    profile = {k: data[k] for k in PROFILE_FIELDS if k in data}

    print(f"Profile: {profile.get('title', 'Untitled')}")
    print(f"  Ratio: 1:{profile.get('ratio')}")
    print(f"  Bloom: {profile.get('bloomTemperature')}C / {profile.get('bloomDuration')}s / {profile.get('bloomRatio')}x")
    if profile.get("batchPulsesEnabled"):
        temps = profile.get("batchPulseTemperatures", [])
        print(f"  Batch: {profile.get('batchPulsesNumber')} pulses @ {profile.get('batchPulsesInterval')}s")
        print(f"  Temps: {temps}")
    if profile.get("ssPulsesEnabled"):
        temps = profile.get("ssPulseTemperatures", [])
        print(f"  SS:    {profile.get('ssPulsesNumber')} pulses @ {profile.get('ssPulsesInterval')}s")
        print(f"  Temps: {temps}")

    if dry_run:
        print("\n[dry run] Would upload this profile. Skipping.")
        return

    email = os.getenv("FELLOW_EMAIL")
    password = os.getenv("FELLOW_PASSWORD")
    if not email or not password:
        print("Error: FELLOW_EMAIL and FELLOW_PASSWORD must be set in .env")
        sys.exit(1)

    aiden = FellowAiden(email=email, password=password)
    result = aiden.create_profile(profile)
    print(f"\nUploaded: id={result['id']}, title={result['title']}")


if __name__ == "__main__":
    main()
