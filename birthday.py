import datetime

# today's date
today = datetime.date(2025, 8, 25)

# birthday
birthday = datetime.date(2025, 11, 26)

# days difference
days_left = (birthday - today).days
print(f"Days until birthday: {days_left}")
