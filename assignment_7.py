import calendar
year = int(input("enter year:"))
month_input = input("enter month:")
if month_input.isdigit():
    month = int(month_input)
else:
    month = list(calendar.month_name).index(month_input.capitalize())
    print(calendar.month(year, month))