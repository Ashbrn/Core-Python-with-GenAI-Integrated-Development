# Task 1: read and display product details.
product_name = input('Enter a Product Name:')
product_id = input(f'Enter {product_name} ID:')
product_cost = input(f'Enter {product_name} Cost:')
dispatch_status = input('Enter dispatch status:')

print(f'''Product name is:{product_name}
----------------------------------
{product_name} ID is:{product_id}
---------------------
{product_name} Cost is:{product_cost}
---------------------------
Dispatch status:{dispatch_status}
---------------------------------''')
