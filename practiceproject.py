bin = input("Enter a binary number: ")

def bin_convert():
    dec = 0
    power = 0

    for digit in reversed(bin):
        dec += int(digit) * (2 ** power)
        power += 1
    print(f"From binary to decimal: {dec}")

bin_convert()