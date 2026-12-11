"""
Topic: datetime
---------------
| Class      | Holds                      | Example                          |
|------------|----------------------------|----------------------------------|
| date       | year, month, day           | date(2026, 12, 4)                |
| time       | hour, minute, second       | time(14, 30)                     |
| datetime   | date + time                | datetime(2026, 12, 4, 14, 30)    |
| timedelta  | a DURATION                 | timedelta(days=7, hours=2)       |
| timezone   | fixed UTC offset           | timezone.utc                     |

strftime = datetime -> string (format)     strptime = string -> datetime (parse)
Fixed dates are used below so the output is always the same.
"""

from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

# 1. Current date and time (output changes every run)
print("Today:", date.today())
print("Now:  ", datetime.now())

# 2. Creating objects
d = date(2026, 12, 4)
t = time(14, 30, 5)
dt = datetime(2026, 12, 4, 14, 30, 5)
print(d, t, dt)                         # 2026-12-04 14:30:05 2026-12-04 14:30:05
print(dt.year, dt.month, dt.day, dt.hour, dt.minute)   # 2026 12 4 14 30
print(d.weekday(), d.isoweekday())      # 4 5   (Mon=0 / Mon=1 -> Friday)
print(datetime.combine(d, t))           # 2026-12-04 14:30:05

# 3. Formatting: strftime
print(dt.strftime("%d/%m/%Y"))          # 04/12/2026
print(dt.strftime("%d %B %Y, %I:%M %p"))   # 04 December 2026, 02:30 PM
print(dt.strftime("%A"))                # Friday
print(dt.isoformat())                   # 2026-12-04T14:30:05

# 4. Parsing: strptime
parsed = datetime.strptime("15-08-1947 09:00", "%d-%m-%Y %H:%M")
print(parsed)                           # 1947-08-15 09:00:00
print(datetime.fromisoformat("2026-12-04T14:30:05"))   # 2026-12-04 14:30:05

# 5. timedelta: date arithmetic
print(d + timedelta(days=30))           # 2027-01-03
print(dt - timedelta(hours=5, minutes=30))   # 2026-12-04 09:00:05
gap = date(2027, 1, 1) - d
print(gap, gap.days)                    # 28 days, 0:00:00 28
print(timedelta(hours=36).total_seconds())   # 129600.0

# 6. Comparing dates
deadline = date(2026, 12, 31)
print(d < deadline)                     # True

# 7. Age calculation
dob = date(2004, 8, 15)
age = d.year - dob.year - ((d.month, d.day) < (dob.month, dob.day))
print("Age:", age)                      # Age: 22

# 8. Timestamps (seconds since 1 Jan 1970 UTC)
utc_dt = datetime(2026, 12, 4, 9, 0, tzinfo=timezone.utc)
ts = utc_dt.timestamp()
print(ts)                               # 1796374800.0
print(datetime.fromtimestamp(ts, tz=timezone.utc))   # 2026-12-04 09:00:00+00:00

# 9. Time zones: always store UTC, convert for display
ist = timezone(timedelta(hours=5, minutes=30))
print(utc_dt.astimezone(ist))           # 2026-12-04 14:30:00+05:30
try:
    print(utc_dt.astimezone(ZoneInfo("Asia/Kolkata")))   # 2026-12-04 14:30:00+05:30
except ZoneInfoNotFoundError:
    print("Install tz data on Windows: pip install tzdata")
