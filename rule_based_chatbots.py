import re,random
from colorama import Fore, init
init(autoreset=True)

destinations = {
"beaches": ["Bali", "Maldives", "Phuket"],
"mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
"cities": ["Tokyo", "Paris", "New York"]
}

jokes = [
"Why don't programmers like nature? Too many bugs!",
"Why did the computer go to the doctor? Because it had a virus!",
"Why do travelers always feel warm? Because of all their hot spots!"
]

def normalize_input(text):
    return re.sub (r"\s+","  ",text.strip().lower())

def recommend():
    print(Fore. CYAN,"Beaches,mountains or oceans?")
    preference = input(Fore.YELLOW,"You:")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN,f"How about {suggestion}?")
        print(Fore.CYAN,"Do you like it? (yes/no).")
        answer = input(Fore.YELLOW + "You: ").lower()
        