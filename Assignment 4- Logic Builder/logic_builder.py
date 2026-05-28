# Logic Builder - FizzBuzz Program

# Function to check FizzBuzz logic
def fizz_buzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)

# Counters
fizz_count = 0
buzz_count = 0
fizzbuzz_count = 0

# Loop from 1 to 50
print("===== FizzBuzz Output =====")

for i in range(1, 51):
    result = fizz_buzz(i)
    print(result)

    # Counting occurrences
    if result == "Fizz":
        fizz_count += 1
    elif result == "Buzz":
        buzz_count += 1
    elif result == "FizzBuzz":
        fizzbuzz_count += 1

# Display counts
print("\n===== Count Summary =====")
print("Fizz Count:", fizz_count)
print("Buzz Count:", buzz_count)
print("FizzBuzz Count:", fizzbuzz_count)