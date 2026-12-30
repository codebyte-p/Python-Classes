# def greet_user(name, greeting="Hello"):
#     print(f"{greeting}, {name}!")

# greet_user("Alice")

# greet_user("Bob", "Welcome")

# def calculate_average(*marks):
#     if not marks:
#         return 0
#     return sum(marks) / len(marks)

# # Testing with 3 marks
# print("Average of 3 marks:", calculate_average(80, 90, 70))

# # Testing with 5 marks
# print("Average of 5 marks:", calculate_average(85, 92, 78, 88, 95))

# def find_min_max(numbers):
#     return min(numbers), max(numbers)

# my_list = [42, 15, 88, 7, 34, 61]

# # Unpacking the returned tuple into two variables
# smallest, largest = find_min_max(my_list)

# print("Smallest value:", smallest)
# print("Largest value:", largest)

def is_even(n):
    return n % 2 == 0

for num in range(1, 21):
    if is_even(num):
        print(num, end=" ")


# def create_secret():
#     local_var = "Hidden inside function"
#     return local_var

# result = create_secret()
# print(result)