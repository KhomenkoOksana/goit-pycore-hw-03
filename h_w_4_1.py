import datetime
# Завдання 1

def get_days_from_today(date):
    try:
        # Перетворюємо рядок у datetime
        given_date = datetime.datetime.strptime(date, '%Y-%m-%d').date()

        # Отримуємо поточну дату
        today = datetime.date.today()

        # Різниця між датами
        delta = today - given_date

        return delta.days

    except ValueError:
        raise ValueError("Неправильний формат вхідних даних.")

print(get_days_from_today('2026-10-01'))

