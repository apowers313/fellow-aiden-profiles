"""Test script to verify Fellow Aiden API connection and list existing profiles."""

import os
import sys
from dotenv import load_dotenv

load_dotenv()

email = os.getenv("FELLOW_EMAIL")
password = os.getenv("FELLOW_PASSWORD")

if not email or not password:
    print("Error: FELLOW_EMAIL and FELLOW_PASSWORD must be set in .env")
    sys.exit(1)

from fellow_aiden import FellowAiden

print("Authenticating with Fellow API...")
aiden = FellowAiden(email=email, password=password)

print(f"Device: {aiden.get_display_name()}")
print(f"Brewer ID: {aiden.get_brewer_id()}")

profiles = aiden.get_profiles()
print(f"\nFound {len(profiles)} profiles:")
for p in profiles:
    title = p.get("title", "Untitled")
    ratio = p.get("ratio", "?")
    bloom = "bloom" if p.get("bloomEnabled") else "no bloom"
    print(f"  - {title} (ratio 1:{ratio}, {bloom})")
