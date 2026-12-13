# Task 5: inspect and update the device configuration records.
device_records = [
    {'id': 'R1', 'name': 'routerA', 'config': '/etc/f1'},
    {'id': 'R2', 'name': 'routerB', 'config': '/etc/f2'},
    {'id': 'R3', 'name': 'routerC', 'config': '/etc/f3'},
]

print(type(device_records))
print(device_records[1]['config'])
device_records[2]['config'] = '/etc/lib/f3.cfg'
for device_record in device_records:
    device_record['device_status'] = True
print(device_records)
