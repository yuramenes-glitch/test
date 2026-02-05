name = input("Hello! What is your name? ")
print(f"Hello, {name}!")

# Gender
while True:
    gender = input("Are you a boy or a girl? ").lower()

    if gender == "boy":
        print("So... You are a boy!")
        break
    elif gender == "girl":
        print("You are a girl!")
        break
    else:
        print("Please type only 'boy' or 'girl'.")

# Age
while True:
    age = input("How old are you? ")

    if age.isdigit():
        age = int(age)
        break
    else:
        print("Please enter a number.")

print(f"You are {age} years old!")

# Fun reactions
if age < 12:
    print("WOW! You're super young!!")
elif age < 18:
    print("Cool! A teenager, huh?")
elif age < 60:
    print("Woah! Living your best life, eh buddy?")
else:
    print("Legend status unlocked, my good friend!")

