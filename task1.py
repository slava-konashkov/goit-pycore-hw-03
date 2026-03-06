from datetime import datetime


def get_days_from_today(date):
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        raise ValueError(f"Невірний формат дати: '{date}'. Очікується 'РРРР-ММ-ДД'.")

    today = datetime.today().date()
    return (today - target_date).days


if __name__ == "__main__":
    print(get_days_from_today("2021-10-09"))
