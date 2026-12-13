# Task 1: update network settings and write the result in INI format.
import pprint

network_settings = {}
with open('networks.cfg', 'r') as input_file:
    for line_text in input_file:
        line_text = line_text.strip()
        setting_name, setting_value = line_text.split('=')
        network_settings[setting_name] = setting_value

pprint.pprint(network_settings)

network_settings['onboot'] = 'true'
network_settings['bootproto'] = 'static'
network_settings['IPADDR'] = '10.20.30.40'
network_settings['PREFIX'] = 24
network_settings['DOMAIN'] = 'example.com'
network_settings['DNS1'] = '122.344.55.55'
network_settings['DNS2'] = '333.444.23.44'

print()
pprint.pprint(network_settings)
with open('new_networks.cfg', 'w') as output_file:
    for setting_name in network_settings:
        output_file.write(f'{setting_name}={network_settings[setting_name]}\n')

