# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from imports.ltc_transaction_checker import check_deposits

def dogeTransactionChecker(publicKey):
    return check_deposits('doge', 'dogecoin', publicKey)
