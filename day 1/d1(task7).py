# Task 6: add 100 when the input contains only digits.
user_value = input('Enter n value:')
if user_value.isdigit():
    updated_value = int(user_value) + 100
    print(f'Updated n value:{updated_value}')
else:
    print(f'Sorry given n value :{user_value} is not a digit')
