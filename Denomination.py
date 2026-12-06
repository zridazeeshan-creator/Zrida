def no__notes(a):
    Q = [2000, 1000, 500, 100, 50, 20, 10]
    x = 0
    for i in range (7):
        q = Q[i]
        x = a // q
        a = a % q
        print("notes of {} is {}".format(q, x))
amount = int(input("Enter total amount: "))
no__notes(amount)