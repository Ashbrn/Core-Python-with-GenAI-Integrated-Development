# Task 1: calculate vendor billing totals and append each transaction to a log.
import time

class VendorBilling:
    def __init__(self, vendor_name, vendor_tax_id):
        self.vendor_name = vendor_name
        self.vendor_tax_id = vendor_tax_id
        print(f'Vendor - {self.vendor_name} Enrollment is Done')

    def billing(self, item_name, item_cost=0.0, item_quantity=0):
        self.item_name = item_name
        self.item_cost = item_cost
        self.item_quantity = item_quantity
        self.subtotal = self.item_cost * self.item_quantity
        self.tax_amount = self.subtotal * 0.18
        self.total_with_tax = self.subtotal + self.tax_amount
        with open('vendor_billing.log', 'a') as log_file:
            log_file.write(f'Vendor:{self.vendor_name}\t GST:{self.vendor_tax_id}\t')
            log_file.write(f'Product:{self.item_name}\t BillingCost(include GST):{self.total_with_tax}\t')
            log_file.write(f'Billing date:{time.ctime()}\n')

vendor_one = VendorBilling('KLabs', 'GST123')
vendor_one.billing('switch', 1000, 3)
vendor_one.billing('router', 1250.32, 6)
vendor_one.billing('SANdevices', 5000, 2)

vendor_two = VendorBilling('KeySights', 'GST423')
vendor_two.billing('router', 500, 8)
vendor_one.billing('pX', 4000, 7)
vendor_two.billing('SANdevices', 3500, 5)
