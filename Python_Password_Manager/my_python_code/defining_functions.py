"""
In a new file, define and execute some functions, one for each task below...

Add two numbers together
Add three numbers together
Concatenate the names of a few of your closest friends
Calculate the number of seconds in X weeks, where X is a number (like 3)

"""

def add_two_numbers(num1, num2):
    print(num1 + num2)


def add_three_numbers(num1, num2, num3):
    print(num1 + num2 + num3)

def friends_name(name1, name2, name3):
    print(f"{name1}, {name2}, {name3} are my friends")

def seconds_in_weeks(weeks):
    one_day_seconds = 24 * 60 * 60
    one_week_seconds = 7 * one_day_seconds

    result = weeks * one_week_seconds
    print(f"{weeks} has {result} seconds")


add_two_numbers(3, 5)
add_three_numbers(3, 4, 3)
friends_name("Mac", "San", "Alf")
seconds_in_weeks(1)