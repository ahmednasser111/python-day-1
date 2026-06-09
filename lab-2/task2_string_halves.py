def split_index(text):
    return (len(text) + 1) // 2


a = input("Enter first string: ")
b = input("Enter second string: ")

a_mid = split_index(a)
b_mid = split_index(b)

result = (
    a[:a_mid]
    + b[:b_mid]
    + a[a_mid:]
    + b[b_mid:]
)

print(result)