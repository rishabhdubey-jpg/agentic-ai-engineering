# 2. Loops and conditions (syntax)

# Loop through numbers 1 to 20. For each, print "<n> is even" or "<n> is odd". Bonus: for multiples of 5, print "<n> is a multiple of 5" as well.

for n in range(1, 21):          # range(1, 21) gives 1..20
    if n % 2 == 0:
        print(f"{n} is even")
    else:
        print(f"{n} is odd")
    if n % 5 == 0:
        print(f"{n} is a multiple of 5")