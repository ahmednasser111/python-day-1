def remove_adjacent(nums):
    result = []

    for num in nums:
        if not result or result[-1] != num:
            result.append(num)

    return result


numbers = [1, 2, 2, 3, 3]
print(remove_adjacent(numbers))