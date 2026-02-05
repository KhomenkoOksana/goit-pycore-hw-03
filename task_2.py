import random

# Завдання 2
def get_numbers_ticket(min: int, max: int, quantity: int) -> list:
    if min < 1 :
        return []
    if max > 1000 :
        return []
    if  max - min + 1 < quantity or quantity < 1:
        return []

    result = []

    for _ in range(quantity):
        number = 0
        # В цьому блоці реалізуєм унікальність рандомних чисел у масиві
        # Запускаєм безкінечний цикл while до тих пір поки не випаде помилка, що значить, що такого числа не має
        try:
            while True:
                number = random.randint(min, max)
                result.index(number)
        except ValueError: result.append(number)

    return sorted(result)