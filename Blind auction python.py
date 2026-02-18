import art

bids = {}
continue_bidding = True
print(art.logo)


def find_highest_bidder(bids):  # dictionary
    highest_bidder = 0
    winner = ""
    for bidder in bids:  # check each of them from dictionary, if dictionary like this name:price
        bid_amount = bids[bidder]  # new variable = dictionary[value]
        if bid_amount > highest_bidder:
            highest_bidder = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bidder}")


while continue_bidding:
    name = input("What is your name? ")
    price = int(input("What is your bid? $"))
    bids[name] = price  # name = key     price = value
    should_continue = input("Are there any other bidders? type 'yes' or 'no': ")
    if should_continue == "no":
        continue_bidding = False
        find_highest_bidder(bids)
    elif should_continue == "yes":
        print("\n" * 100)
    else:
        print("You did not type 'yes' or 'no'.")
        break
