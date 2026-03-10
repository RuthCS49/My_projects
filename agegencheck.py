current_year = 2026
birth_year = int(input ("Enter your birth year "))
age = int(current_year - birth_year)
if birth_year < 1946 :
    generation = " Silent Generation"
elif birth_year <= 1964:
    generation = " Baby Boomer"
elif birth_year <= 1980:
    generation = " Gen X"
elif birth_year <= 1996:
    generation = "Millennial"
elif birth_year <= 2012:
    generation = "Gen Z"
else:
    generation = "Gen Alpha"

print(f"your age is {age} years and your generation is {generation}")
