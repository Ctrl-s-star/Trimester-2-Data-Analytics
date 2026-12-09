numbers = [2, 4, 6, 8, 10]
n = len(numbers)
mean = sum(numbers) / n
sum_squared_differences = 0
for number in numbers:
    difference = number - mean
    sum_squared_differences += (difference ** 2)

variance = sum_squared_differences / n
sample_variance = sum_squared_differences / (n - 1)
print("Mean:", mean)
print("Variance:", variance)
print("Sample Variance:", sample_variance)
