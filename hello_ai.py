print("Hello! I am AI Bot. What is your name?")

name = input()

print(f"Nice to meet you {name}!")
print("How are you feeling today? (good/bad); ")
mood = input().lower()
if mood == "good":
    print("Glad to hear that.")
elif mood == "bad":
    print("I see. Sometimes things don't go your way.")
else:
    print("It's hard to put it into words, isn't it?")

print(f"It was nice chatting with you {name}, see you later!")