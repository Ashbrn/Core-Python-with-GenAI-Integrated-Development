# Task 6: register five devices by unique ID and display the records.
device_registry = {}
print(f'No.of devices:{len(device_registry)}')

entry_count = 0
while entry_count < 5:
    device_id = input('Enter a device ID:')
    if device_id in device_registry:
        print(f'Sorry the device {device_id} is already exists')
        continue
    device_name = input('Enter a device name:')
    device_registry[device_id] = device_name
    entry_count += 1

print(f'\nNo.of devices:{len(device_registry)}')
print('List of devices:-')
for device_id in device_registry:
    print(f'{device_id} - {device_registry[device_id]}')
