# Task 3: update the configuration file tuple through a temporary list.
config_paths = ('/etc/f1', '/etc/f2', '/etc/f3', '/etc/f4')
editable_paths = list(config_paths)
removed_path = editable_paths.pop(1)
editable_paths.append('C:\\win32\\f1.cfg')
editable_paths[1] = '/etc/hosts'
config_paths = tuple(editable_paths)
print(config_paths)
