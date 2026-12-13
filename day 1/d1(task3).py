# Task 2: authorize an administrator before choosing the application.
account_name = input('Enter a login name:')
if account_name == 'root' or account_name == 'admin':
    port_number = input('Enter a port number:')
    if int(port_number) > 5000 and int(port_number) < 6000:
        application_name = 'CRM'
    else:
        application_name = 'demoApp'
    print(f'App name is:{application_name} running port number:{port_number}')
else:
    print('Sorry your not admin')
