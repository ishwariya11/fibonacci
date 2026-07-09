a = 0
b = 1
n_terms = 10 
count = 0
print("Fibonacci series:")
while count < n_terms:
    print(a, end=" ")
    a, b = b, a + b
    count += 1