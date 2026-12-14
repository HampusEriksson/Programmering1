# Skapa/definerar en funktion
def welcome():
    print("Welcome to this program!!")


welcome()
welcome()
welcome()
welcome()
welcome()


# Varför - exempel - print_score
def print_score(inskickad_score):
    print(f"Du har {inskickad_score} poäng, bra jobbat!")


score = 17
print_score(score)

if 1 == 1:
    score += 1
    print_score(score)

score = 92 * 3 + 18**4
print_score(score)
# Parametrar - exempel
# f(x)
# Returnera


def f(x):
    return x + 5


def g(x):
    answer = x**2 + 7
    return answer


def square(nr):
    return nr**2


y = f(10)
print(y)

my_nr = int(input("What is your number?"))
print(f"Your number {my_nr} squared is {square(my_nr)}")


# age-checker
def age_checker(age):
    if age >= 20:
        return True
    else:
        return False


your_age = int(input("What is your age?"))

if age_checker(your_age):
    print("Welcome in")
else:
    print("Go away")


def two(a, b):
    return a**2, b**2


def h(x):
    return x**0.5, -(x**0.5)


h(2)
