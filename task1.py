from datetime import datetime

def get_days_from_today(date: str) -> int:
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()
        return (today - target_date).days
    except ValueError:
        raise ValueError("Невірний формат дати. Використовуйте YYYY-MM-DD")
