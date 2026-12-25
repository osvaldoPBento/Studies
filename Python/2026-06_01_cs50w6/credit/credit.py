from cs50 import get_float, get_int, get_string
# Luhn’s Algorithm implemetation by Osvaldo for CS50x 2026


def main():
    # List definitions
    list_odd = []
    list_eve = []
    list_num = []
    odd_prod = []
    odd_sum = 0
    eve_sum = 0
    sum_prod = 0
    size = 0
    lst_dgt = 0
    dgt_len = 0
    xx = ""

    number = get_string("Number: ")
    list_num = list(number)

    # Get list of odd numbers reversed
    for i in range(len(list_num)-2, -1, -2):
        list_odd.append(int(list_num[i]))

    # Get list of even numbers reversed
    for i in range(len(list_num) - 1, - 1, - 2):
        list_eve.append(list_num[i])

    # Get product list of odd digits multiplied by 2
    for i in range(len(list_odd)):
        odd_prod.append(str(int(list_odd[i]) * 2))

    # Get list of digits from odd products
    odd_prod = "".join(odd_prod)
    odd_prod = list(odd_prod)

    # Get the sum product in each list
    for i in range(len(odd_prod)):
        n = int(odd_prod[i])
        odd_sum = odd_sum + n

    for i in range(len(list_eve)):
        n = int(list_eve[i])
        eve_sum = eve_sum + n

    # Sum both products
    sum_prod = eve_sum + odd_sum

    # Get the last digit from sum product's
    str_sum = list(str(sum_prod))
    size = len(str_sum)
    lst_dgt = int(str_sum[size-1])

    if dgt_len < 11:
        print("INVALID")
    if lst_dgt == 0:
        if dgt_len < 16:
            if list_num[0] == "4":
                print("VISA")
            if list_num[0] == "5":
                xx = str(list_num[0]+list_num[1])
                if (xx == "51") or (xx == "52") or (xx == "53") or (xx == "54") or (xx == "55"):
                    print("MASTERCARD")
                else:
                    print("INVALID")
            if list_num[0] == "3":
                xx = str(list_num[0]+list_num[1])
                if (xx == "34") or (xx == "37"):
                    print("AMEX")
                else:
                    print("INVALID")
        if (dgt_len == 13):
            if (list_num[0]) == "4":
                print("VISA")
            else:
                print("INVALID")
    else:
        print("INVALID")


main()
