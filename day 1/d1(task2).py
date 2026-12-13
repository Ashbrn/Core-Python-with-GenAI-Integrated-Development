# Task 1: choose an application from the requested port.
port_number = input('Enter a port number:')
if int(port_number) > 5000 and int(port_number) < 6000:
    application_name = 'CRM'
else:
    application_name = 'demoApp'
print(f'App name is:{application_name} running port number:{port_number}')
