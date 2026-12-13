# Task 2: log PIN successes, failures, and account blocking.
import logging

logging.basicConfig(
    filename='pin_attempt_history.log',
    filemode='a',
    level=logging.INFO,
    format='%(levelname)s %(asctime)s %(message)s',
)

stored_pin = 1234
attempt_count = 0
while attempt_count < 3:
    attempt_count += 1
    entered_pin = input('Enter a pin Number:')
    if int(entered_pin) == stored_pin:
        logging.info(f'Success pin is matched - {attempt_count}')
        print(f'Success - pin is matched - {attempt_count}')
        break
    logging.warning(f'Failed - User input pin {entered_pin} is not matched')

if int(entered_pin) != stored_pin:
    print('Sorry your pin is blocked')
    logging.error('Sorry your pin is blocked')
