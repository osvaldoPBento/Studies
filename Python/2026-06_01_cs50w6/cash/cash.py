from cs50 import get_float


# Ask how many cash the customer is owed
def main():
    while True:
        cash = get_float("Cash: ")
        if cash > 0:
            break

    cash = round(cash * 100)

    # Calculate the number of quarters to give the customer
    quarters = calc_quarters(cash)
    cash = cash - quarters * 25

    # Calculate the number of dimes to give the customer
    dimes = calc_dimes(cash)
    cash = cash - dimes * 10

    # Calculate the number of nickels to give the customer
    nickels = calc_nickels(cash)
    cash = cash - nickels * 5

    # Calculate the number of pennies to give the customer
    pennies = calc_pennies(cash)
    cash = cash - pennies * 1

    # Sum coins
    coins = quarters + dimes + nickels + pennies

    # Print total number of coins to give the customer
    print(coins)


def calc_quarters(cash):
    return cash // 25


def calc_dimes(cash):
    return cash // 10


def calc_nickels(cash):
    return cash // 5


def calc_pennies(cash):
    return cash // 1


if __name__ == "__main__":
    main()
