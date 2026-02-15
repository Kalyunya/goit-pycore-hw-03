from task1 import get_days_from_today
from task2 import get_numbers_ticket
from task3 import normalize_phone
from task4 import get_upcoming_birthdays


def test_task1():
    print("=== Task 1: get_days_from_today ===")
    print("2020-10-09 ->", get_days_from_today("2020-10-09"))
    print("2025-01-01 ->", get_days_from_today("2025-01-01"))
    print()


def test_task2():
    print("=== Task 2: get_numbers_ticket ===")
    numbers = get_numbers_ticket(1, 49, 6)
    print("Lottery numbers:", numbers)
    print()


def test_task3():
    print("=== Task 3: normalize_phone ===")
    raw_numbers = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]

    normalized = [normalize_phone(num) for num in raw_numbers]
    for n in normalized:
        print(n)
    print()


def test_task4():
    print("=== Task 4: get_upcoming_birthdays ===")
    # users = [
    #     {"name": "John Doe", "birthday": "1985.01.23"},
    #     {"name": "Jane Smith", "birthday": "1990.01.27"},
    #     {"name": "Alex Brown", "birthday": "1992.12.31"},
    # ]

    users = [
    {"name": "Test Today", "birthday": "1990.02.15"},
    {"name": "Test Tomorrow", "birthday": "1991.02.16"},
    {"name": "Test Weekend", "birthday": "1985.02.17"},
    ]

    upcoming_birthdays = get_upcoming_birthdays(users)
    print("Список привітань на цьому тижні:", upcoming_birthdays)

    for u in upcoming_birthdays:
        print(u)

    print()
    
    # upcoming = get_upcoming_birthdays(users)
    # for u in upcoming:
    #     print(u)
    # print()


if __name__ == "__main__":
    test_task1()
    test_task2()
    test_task3()
    test_task4()
