# Fellow Aiden Profiles

Tools and scripts for managing brew profiles on the Fellow Aiden coffee brewer via the Fellow API.

## Project Setup

- **Python 3.10** with `fellow-aiden` library installed from fork: `pip install --force-reinstall --no-cache-dir git+https://github.com/apowers313/fellow-aiden.git`
- **Dependencies**: `python-dotenv`, `fellow-aiden` (from fork), `pydantic`, `requests`
- **Credentials**: `.env` file with `FELLOW_EMAIL` and `FELLOW_PASSWORD` (never commit)

## Fellow Aiden API

- The `fellow-aiden` pip package (upstream: https://github.com/9b/fellow-aiden) has a bug where the `/devices` endpoint no longer returns `profiles` and `schedules` inline
- Our fork (https://github.com/apowers313/fellow-aiden) fixes this with lazy-loading `@property` methods that fetch from separate endpoints
- The library's debug logging is very verbose; suppress with `logging.getLogger("FELLOW-AIDEN").setLevel(logging.WARNING)`

### Key API Details

- **Device name**: "Bob the Brewer"
- **Device ID**: `FB_0ecb1645-fb3e-2b20-0cae-0ae93fd76222`
- **Brewer model**: EBRMB-NA, firmware 1.4.21
- **Elevation**: 270 (relevant for brew temperature calibration)
- **Profile count**: 23 (9 custom, 4 Fellow defaults, 10 Drops)
- Profiles use the `profiles` property (not `get_profiles()`) in the forked library
- Temperatures are in Celsius in the API
- Brew.link sharing URLs: `https://brew.link/p/<SHORT_CODE>`

### Profile Schema (required fields)

```python
{
    "profileType": 0,          # 0 = hot brew, 1 = cold brew
    "title": str,              # max 50 chars
    "ratio": float,            # 14-20 in 0.5 steps (coffee-to-water ratio 1:N)
    "bloomEnabled": bool,
    "bloomRatio": float,       # 1, 1.5, 2, 2.5, 3
    "bloomDuration": int,      # 1-120 seconds
    "bloomTemperature": float, # 50-99 C in 0.5 steps
    "ssPulsesEnabled": bool,
    "ssPulsesNumber": int,     # 1-10
    "ssPulsesInterval": int,   # 5-60 seconds
    "ssPulseTemperatures": [float],  # list matching ssPulsesNumber, each 50-99 C
    "batchPulsesEnabled": bool,
    "batchPulsesNumber": int,  # 1-10
    "batchPulsesInterval": int,  # 5-60 seconds
    "batchPulseTemperatures": [float],  # list matching batchPulsesNumber, each 50-99 C
}
```

### Usage Example

```python
import os, logging
from dotenv import load_dotenv
from fellow_aiden import FellowAiden

logging.getLogger("FELLOW-AIDEN").setLevel(logging.WARNING)
load_dotenv()

aiden = FellowAiden(
    email=os.getenv("FELLOW_EMAIL"),
    password=os.getenv("FELLOW_PASSWORD"),
)

# List profiles
for p in aiden.profiles:
    print(f"{p['title']} (ratio 1:{p['ratio']})")

# Create profile
result = aiden.create_profile({...})

# Delete profile
aiden.delete_profile_by_id("p9")

# Import from brew.link
aiden.create_profile_from_link("https://brew.link/p/bFUU")
```

## Files

- `test_connection.py` -- verifies API connection and lists all profiles
- `.env` -- Fellow account credentials (gitignored)
- `tmp/` -- scratch scripts (gitignored)
