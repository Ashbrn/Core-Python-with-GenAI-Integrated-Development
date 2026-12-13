# Task 2: record each PIN attempt and report when the PIN is blocked.
import time

stored_pin = 1234
attempt_count = 0
attempt_limit = 3
with open('pin_history.log', 'a') as history_file:
    while attempt_count < attempt_limit:
        entered_pin = input('Enter a pin Number:')
        attempt_count += 1
        if int(entered_pin) == stored_pin:
            history_file.write(
                f'Success pin is matched - {attempt_count} pin entry date/time: {time.ctime()}\n'
            )
            print(f'Success pin is matched - {attempt_count}')
            break
        history_file.write(
            f'Failed user input pin:{entered_pin} - pin entry date/time:{time.ctime()}\n'
        )

    if int(entered_pin) != stored_pin:
        print('pin is blocked')
        history_file.write(f'pin is blocked at {time.ctime()}\n')
