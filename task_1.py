import datetime

# Завдання 1
def get_days_from_today(date: str) -> int:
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

