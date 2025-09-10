import datetime

def greet():
    now = datetime.datetime.now()
    print(f"Hello! The current time is {now.strftime('%Y-%m-%d %H:%M:%S')}")

greet()
