def mean(numbers: list[int | float]) -> float:
    if len(numbers) == 0:
        raise ValueError("Numbers must not be empty")
    return sum(numbers) / len(numbers)


def median(numbers: list[int | float]) -> float:
    if len(numbers) == 0:
        raise ValueError("Numbers must not be empty")

    sorted_numbers = sorted(numbers)
    len_numbers = len(sorted_numbers)

    if len_numbers % 2 == 1:
        return sorted_numbers[len_numbers // 2]

    elif len_numbers % 2 == 0:
        mid_right = sorted_numbers[len_numbers // 2]
        mid_left = sorted_numbers[len_numbers // 2 - 1]
        return (mid_right + mid_left) / 2
