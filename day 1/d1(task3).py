# Task 2: authorize an administrator before choosing the application.
username=input("Enter username: ")
if(username=="root" or "admin"):
    port=int(input("Enter port number: "))
    if port >5001 and port < 5999:
        app="CRM"
    else:
        app="demoapp"
    print(f'App name is : {app} running on port : {port}')
else:
    print("you are not admin if username is not root or admin")
