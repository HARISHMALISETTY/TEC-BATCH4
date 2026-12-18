num = 2
for i in range(1, 4):
    for j in range(i, 6):
        print("  ", end="")
    count=2*i-1
    for j in range(1, count+1):
        while True:
            is_prime = True
            for k in range(2, num):
                if num % k == 0:
                    is_prime = False
                    break
            if is_prime:
                print(num, end=" ")
                num = num + 1
                break
            num = num + 1
    print()