from datetime import datetime as dt

# 
now = dt.now()
print(now)
print(now.year)
print(now.month)

# Formatting date
print(now.strftime("%d-%m-%Y")) # 10-12-2026
print(now.strftime("%B %d, %Y")) # December 10, 2026


# Calculating future/past time dates
from datetime import timedelta as td

print(now+td(days=17))

# Finding difference between time in dates
start = dt(year=2026,month=12,day=10)
end = dt(year=2027,month=4,day=27)

diff = end - start
print(diff)
