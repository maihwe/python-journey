def solution(celsius):
    fahrenheit = (float(celsius) * 9 / 5) + 32

    return round(fahrenheit, 2)
print(solution(25))