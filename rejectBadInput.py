def solution(value):
    try:
        number = float(value)
        return round(number * 2, 2)
    except valueError:
        return "Invalid number"
print(solution("12.5"))
