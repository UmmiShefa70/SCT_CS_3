import string


def password_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    print("\nPassword Analysis")
    print("------------------")
    print("Length :", len(password))
    print("Score  :", score, "/5")

    if score <= 2:
        print("Strength : Weak")

    elif score == 3 or score == 4:
        print("Strength : Medium")

    else:
        print("Strength : Strong")


while True:

    pwd = input("\nEnter Password: ")

    password_strength(pwd)

    again = input("\nCheck another password? (Y/N): ").upper()

    if again != "Y":
        print("Thank You!")
        break