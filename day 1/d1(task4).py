# Task 3: map a shell name to its profile file.
requested_shell = input('Enter a shell name:')
if requested_shell == 'bash':
    profile_path = '/etc/bashrc'
elif requested_shell == 'ksh':
    profile_path = '/etc/kshrc'
elif requested_shell == 'csh':
    profile_path = '/etc/cshrc'
else:
    requested_shell = '/bin/nologin'
    profile_path = '/etc/profile'
print(f'Shell name is:{requested_shell} and profile filename:{profile_path}')
