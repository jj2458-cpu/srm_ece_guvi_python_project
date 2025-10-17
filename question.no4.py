val = input("enter a string")
is_palindrome=True

for i in range(len(val) // 2):
    if val[i] != val[-i - 1]:
        is_palindrome=False
        break
if is_palindrome:
    print(f"{val} is a palindrome")
else:
    print(f"{val} is not a palindrome")
