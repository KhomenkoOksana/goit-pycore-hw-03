import datetime

# Завдвння №4
def get_upcoming_birthdays(users: list) -> list:
    """
        Повертає список користувачів, яких потрібно привітати
        протягом наступних 7 днів включно з поточним днем.
        Якщо день народження припадає на вихідний —
        дата привітання переноситься на понеділок.
    """
    result = []
    date_now = datetime.date.today()

    for user in users:
        birthday =  datetime.datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        # замінюєм рік на поточний
        birthday = birthday.replace(year=date_now.year)

        if birthday < date_now:
            # якщо день народження вже пройшов, то додаємо рік.
            birthday.replace(year=date_now.year+1)

        delta =  birthday - date_now

        # перевірка тільки на 7 днів вперед
        if 0 < delta.days <= 7:
            # якщо день народження випадає на вихідний, робимо зсув на наступний понеділок
            birthday = birthday if birthday.weekday() < 5 else birthday + datetime.timedelta(days=7 - birthday.weekday())

            result.append({"name":user["name"], 'congratulation_date': birthday.strftime("%Y.%m.%d")})

    return result