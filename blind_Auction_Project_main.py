import art
print(art.logo)

def highest_bidder():
    winning_bid = max(dictionary.values())
    for k, v in dictionary.items():
        if v == winning_bid:
            winning_name = k

    print(f"The winner is {winning_name} with a bid of ${winning_bid}")

choice = "yes"
dictionary = {}

while choice == "yes":

    name = input("What is your name?: ")
    bid = int(input("What is your bid?: $"))

    dictionary[name] = bid

    choice = input("Are there any other bidders? Type 'yes' or 'no'.\n")
    if choice == "yes":
        print("\n" * 40)
    elif choice == "no":
        highest_bidder()


