import datetime
import bday_messages

todays_date = datetime.date.today()
next_birthday = datetime.date(2026, 7, 4)
interstellar_release_date = datetime.date(2014, 11, 7)

days_away = next_birthday - todays_date
age_of_interstellar = todays_date - interstellar_release_date

if todays_date == next_birthday:
    print(bday_messages.random_message)
else:
    print(f"my next birthday is on {days_away.days} days away!")
print()
print(f"Interstellar is {age_of_interstellar.days} days old")
