# Task 2: collect five unique device names.
device_names = []
print(f'No.of devices:{len(device_names)}')

entry_count = 0
while entry_count < 5:
    device_name = input('Enter a device name:')
    if device_name in device_names:
        print(f'Sorry the device {device_name} is already exists')
        continue
    device_names.append(device_name)
    entry_count += 1

print(f'\nNo.of devices:{len(device_names)}')
print('List of devices:-')
for device_name in device_names:
    print(device_name)
