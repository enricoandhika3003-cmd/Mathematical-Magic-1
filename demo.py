x = int(input("Enter a random number into the Armstrong checker: "))

digits = len(str(x))

sum = 0
temp = x

while temp > 0:
    digit = temp % 10
    sum += digit ** digits
    temp //= 10

if x < 0:
    print("Please enter a positive number")
elif x == sum:
    print(x, "is an Armstrong number")
else:
    print(x, "is not an Armstrong number")


n = int(input("Enter a random number into the Factor checker: "))

def factors(n):
    print(f"The factors of {n} are: ")
    for i in range(1, n+1):
        if n%i == 0:
            print(i)

factors(n)


def roman_int(romaninput):
    roman = {'M': 1000,'D': 500 ,'C': 100,'L': 50,'X': 10,'V': 5,'I': 1}
    
    integer = 0
    
    for i in range(0, len(romaninput)-1):
        if roman[romaninput[i]] < roman[romaninput[i+1]]:
            integer -= roman[romaninput[i]]
        else:
            integer += roman[romaninput[i]]
    return integer + roman[romaninput[-1]]

roman = input("Enter a random Roman Numeral: ")

print(f"Integer value is: {roman_int(roman)}")

