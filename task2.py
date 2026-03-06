import random


def get_numbers_ticket(min, max, quantity):
    if min < 1 or max > 1000 or quantity < 1 or quantity > (max - min + 1) or min > max:
        return []

    return sorted(random.sample(range(min, max + 1), quantity))


def get_numbers_ticket_set(min, max, quantity):
    if min < 1 or max > 1000 or quantity < 1 or quantity > (max - min + 1) or min > max:
        return []

    numbers = set()
    while len(numbers) < quantity:
        numbers.add(random.randint(min, max))

    return sorted(numbers)


if __name__ == "__main__":
    lottery_numbers = get_numbers_ticket(1, 36, 6)
    print("Ваші лотерейні числа:", lottery_numbers)

    lottery_numbers_set = get_numbers_ticket_set(1, 36, 6)
    print("Ваші лотерейні числа (через множину):", lottery_numbers_set)
