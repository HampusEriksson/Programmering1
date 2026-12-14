# Default värden - raised
def raised(x, y=2):
    return x**y


print(raised(2, 3))
print(raised(2))

# Dela upp program


def easy():
    score = 0
    ans = input("Vad är 1+1?")
    if ans == "2":
        score += 1
    return score


def hard():
    score = 0
    ans = input("Vad är 100+100?")
    if ans == "200":
        score += 3
    return score


score = 0
while True:
    svar = input("Easy or hard quiz?").lower()

    if svar == "easy":
        score += easy()

    elif svar == "hard":
        score += hard()
    elif svar == "stopp":
        break
    else:
        print("Invalid choice")
