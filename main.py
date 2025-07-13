import bday_messages, datetime

date = datetime.date.today()
next_birthday=datetime.date(2026,6,3)

days_away= next_birthday - date

if date == next_birthday :
    bday_messages()
else:
    print(f"My next birthday is {days_away.days} days away!")