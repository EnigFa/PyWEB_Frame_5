from datetime import date, timedelta

from django.shortcuts import render

USERS = {
    "admin": ("12345", "Адміністратор"),
    "user": ("12345", "Користувач"),
}


def login_view(request):
    result = None
    if request.method == "POST":
        username = request.POST.get("username", "")
        password = request.POST.get("password", "")
        data = USERS.get(username)
        if data and data[0] == password:
            result = f"Вітаємо, {username}! Рівень доступу: {data[1]}"
        else:
            result = "Неправильні параметри входу"
    return render(request, "login.html", {"result": result})


def numbers_view(request):
    result = None
    if request.method == "POST":
        try:
            a, b, c = [float(request.POST.get(f"n{i}", 0)) for i in range(1, 4)]
            op = request.POST.get("operation")
            if op == "min":
                result = f"Мінімум: {min(a, b, c)}"
            elif op == "max":
                result = f"Максимум: {max(a, b, c)}"
            elif op == "avg":
                result = f"Середнє арифметичне: {(a + b + c) / 3}"
            else:
                result = "Невідома операція"
        except ValueError:
            result = "Введіть коректні числа"
    return render(request, "numbers.html", {"result": result})


def register_view(request):
    data = None
    if request.method == "POST":
        data = {
            "first_name": request.POST.get("first_name", ""),
            "last_name": request.POST.get("last_name", ""),
            "age": request.POST.get("age", ""),
            "email": request.POST.get("email", ""),
            "gender": request.POST.get("gender", ""),
            "address": request.POST.get("address", ""),
            "news": "Так" if request.POST.get("news") else "Ні",
        }
    return render(request, "register.html", {"data": data})


def programmer_day_view(request):
    result = None
    if request.method == "POST":
        try:
            year = int(request.POST.get("year", 0))
            d = date(year, 1, 1) + timedelta(days=255)
            months = [
                "січня", "лютого", "березня", "квітня", "травня", "червня",
                "липня", "серпня", "вересня", "жовтня", "листопада", "грудня",
            ]
            weekdays = [
                "понеділок", "вівторок", "середа", "четвер",
                "п'ятниця", "субота", "неділя",
            ]
            result = f"{d.day} {months[d.month - 1]} ({weekdays[d.weekday()]})"
        except ValueError:
            result = "Введіть коректний рік"
    return render(request, "programmer_day.html", {"result": result})
