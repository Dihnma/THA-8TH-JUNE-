import calendar

year = int(input("enter year: "))

months = {"january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
          "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12}

start = input("enter start of the month (name or number): ")
end = input("enter end of the month (name or number): ")


if start.isdigit():
    start_m = int(start)
else:
    start_m = months[start.lower()]

if end.isdigit():
    end_m = int(end)
else:
    end_m = months[end.lower()]

for m in range(start_m, end_m + 1):
    print(calendar.month(year, m))