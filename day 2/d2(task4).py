# Task 4: update the server inventory.
server_linux = ['Linux', 'bash', 'root', '16Gb-RAM', 'i5']
server_ol5 = ['OL5', 'KSH', 'userA', '8Gb-RAM', 'i3']
server_ol6 = ['OL6', 'TCSH', 'userB', '8Gb-RAM', 'i7']
server_inventory = [server_linux, server_ol5, server_ol6]

server_inventory[1][3] = '16Gb-RAM'
server_inventory[2].append('550GB SSD')
server_inventory.append(['DEB15', '/bin/bash', 'admin', '16Gb-RAM', 'i7', 'systemD'])
print(server_inventory)
