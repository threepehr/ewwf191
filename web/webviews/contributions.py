from paypalrestsdk    import Payment, ResourceNotFound
from django.shortcuts import render, redirect

import datetime 
import paypalrestsdk

paypal_url          = 'https://api.paypal.com'
transactions_cmd    = '/v1/reporting/transactions'
account_balance_cmd = '/v2/wallet/balance-accounts'

STATUS = {
	'D': 'Denied',
	'S': 'Completed',
	'P': 'Pending',
	'V': 'Refunded',
	'F': 'Partially Refunded',
}

class Transaction():

    def __init__(self):

        self.id             = None
        self.fee            = None
        self.date           = None
        self.amount         = None
        self.status         = None
        self.currency       = None
        self.ending_balance = None

    def get_hidden_id(self):

        l = len(self.id)
        if l < 8:
            return 'Hidden'

        val = '************' 
        val += self.id[l-4:]

        return val

def contributions_view(request): 

    my_account = paypalrestsdk.Api({
        "mode": "live", 
        "client_id": "Aa1ugYBW6p9RwGPQn9ejxsVTRObmq-4eA8mx6I-ObI39VH12MqwZpdAMxkROKHBvBC5Gg4tHy-YVIkP4",
        "client_secret": "ED7GiihFEVgVL2TfrCVhgiV-bxza4FJ7RAleZCHwxvP4edEEYwBv-k5KJmFhvtYTrh6oSe_ncm2gW4H8"
        }
    )

    end_date   = datetime.date.today()
    start_date = end_date - datetime.timedelta(30) 
    query = paypal_url + transactions_cmd + "?start_date=%sT00:00:00Z&end_date=%sT00:00:00Z" % (start_date, end_date) 
    response = my_account.request(query, 'GET', {})

    transactions = [] 
    transaction_details = response['transaction_details']
    transaction_details.reverse() 

    for item in transaction_details: 

    	transaction                = Transaction()
    	transaction.id             = item['transaction_info']['transaction_id']
    	transaction.date           = item['transaction_info']['transaction_initiation_date']
    	transaction.date           = transaction.date.replace('T', ', ').replace('+0000', '')
    	transaction.amount         = item['transaction_info']['transaction_amount']['value']
    	transaction.status         = STATUS[item['transaction_info']['transaction_status']]
    	transaction.currency       = item['transaction_info']['transaction_amount']['currency_code']
    	transaction.ending_balance = item['transaction_info']['ending_balance']['value']

    	if 'fee_amount' in item['transaction_info']:
    	   transaction.fee = item['transaction_info']['fee_amount']['value']
    	transactions.append(transaction)

    if transaction_details:
        account_balance  = transaction_details[0]['transaction_info']['ending_balance']['value']
        account_currency = transaction_details[0]['transaction_info']['ending_balance']['currency_code']
    else:
        account_balance  = 'Not available'
        account_currency = ''

    today = datetime.date.today()
    return render(request, 'accounts/contributions.html', 
       { 
          'today'           : today,
          'transactions'    : transactions,
          'account_balance' : account_balance,
          'account_currency': account_currency,
          'page'            : 'contributions',
       }
    )
