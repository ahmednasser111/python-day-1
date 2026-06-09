def all_different(numbers):
    return len(numbers) == len(set(numbers))


print(all_different([1, 5, 7, 9]))
print(all_different([2, 4, 5, 5, 7, 9]))