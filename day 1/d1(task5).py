# Task 4: allow three attempts to enter the stored PIN.
stored_pin = 1234
attempt_count = 0
attempt_limit = 3
while attempt_count < attempt_limit:
    entered_pin = input('Enter a pin Number:')
    attempt_count += 1
    if int(entered_pin) == stored_pin:
        print(f'Success pin is matched - {attempt_count}')
        break

if int(entered_pin) != stored_pin:
    print('pin is blocked')
