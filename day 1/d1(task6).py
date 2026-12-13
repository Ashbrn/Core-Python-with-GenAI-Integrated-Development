# Task 5: calculate the sum of the digits in the sequence.
digit_sequence = '123456789'
digit_total = 0
for digit_character in digit_sequence:
    digit_total += int(digit_character)
else:
    print(f'Sum of {digit_sequence} is {digit_total}')
