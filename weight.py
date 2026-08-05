def solution(killograms):
    killograms = float(killograms)
    grams = killograms * 1000
    pounds = round(killograms * 2.20462, 2)

    return f"Killograms: {killograms}\nGrams: {grams}\nPounds: {pounds}"

print(solution(5))