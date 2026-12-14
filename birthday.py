from datetime import date


# Шаблоны цифр для вывода даты звёздочками
DIGITS = {
    "0": [" *** ", "*   *", "*   *", "*   *", " *** "],
    "1": ["  *  ", " **  ", "  *  ", "  *  ", " *** "],
    "2": [" *** ", "*   *", "   * ", "  *  ", "*****"],
    "3": ["*****", "   * ", "  ** ", "   * ", "*****"],
    "4": ["*   *", "*   *", "*****", "    *", "    *"],
    "5": ["*****", "*    ", "**** ", "    *", "**** "],
    "6": [" *** ", "*    ", "**** ", "*   *", " *** "],
    "7": ["*****", "    *", "   * ", "  *  ", "  *  "],
    "8": [" *** ", "*   *", " *** ", "*   *", " *** "],
    "9": [" *** ", "*   *", " ****", "    *", " *** "],
}

WEEKDAYS = [
    "понедельник", "вторник", "среда", "четверг",
    "пятница", "суббота", "воскресенье",
]


def read_date():
    """Последовательно запрашивает день, месяц и год рождения."""
    while True:
        try:
            day = int(input("Введите день рождения (1-31): "))
            month = int(input("Введите месяц рождения (1-12): "))
            year = int(input("Введите год рождения (например, 2005): "))
            birth_date = date(year, month, day)
            if birth_date > date.today():
                print("Ошибка: дата рождения не может быть в будущем.")
                continue
            return birth_date
        except ValueError:
            print("Ошибка: введена некорректная дата. Попробуйте ещё раз.")


def weekday_of(birth_date: date) -> str:
    """Определяет, какому дню недели соответствует дата."""
    return WEEKDAYS[birth_date.weekday()]


def is_leap_year(year: int) -> bool:
    """Проверяет, является ли год високосным."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def age_on(birth_date: date, today=None) -> int:
    """Определяет, сколько сейчас лет пользователю."""
    today = today or date.today()
    years = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        years -= 1
    return years


def date_to_stars(birth_date: date) -> str:
    """Возвращает дату в формате дд мм гггг, нарисованную звёздочками."""
    groups = [
        f"{birth_date.day:02d}",
        f"{birth_date.month:02d}",
        f"{birth_date.year:04d}",
    ]
    rows = []
    for row in range(5):
        rows.append("   ".join(
            " ".join(DIGITS[ch][row] for ch in group)
            for group in groups
        ))
    return "\n".join(rows)


def main():
    birth_date = read_date()
    print("\nДата рождения:", birth_date.strftime("%d.%m.%Y"))
    print("День недели:", weekday_of(birth_date))
    print("Год високосный:", "да" if is_leap_year(birth_date.year) else "нет")
    print("Возраст:", age_on(birth_date), "лет")
    print("\nДата рождения на электронном табло:\n")
    print(date_to_stars(birth_date))


if __name__ == "__main__":
    main()
