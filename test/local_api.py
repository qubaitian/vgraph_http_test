import time

from dotenv import dotenv_values

import openapi_client
from openapi_client.api.fixed_api import FixedApi
from openapi_client.api.kvstore_api import KvstoreApi

from openapi_client.api.token_api import TokenApi
from openapi_client.api.vnft_api import VnftApi
from openapi_client.api.vnft_bank_api import VnftBankApi
from openapi_client.models.fixed_request import FixedRequest
from openapi_client.api.pnft_api import PnftApi
from openapi_client.api.vnft_merchant_api import VnftMerchantApi
from openapi_client.api.vgateway_api import VgatewayApi

configuration = openapi_client.Configuration(host="http://localhost:9878")

fixed_api = FixedApi(openapi_client.ApiClient(configuration))
kvstore_api = KvstoreApi(openapi_client.ApiClient(configuration))
token_api = TokenApi(openapi_client.ApiClient(configuration))
vnft_api = VnftApi(openapi_client.ApiClient(configuration))
vnft_bank_api = VnftBankApi(openapi_client.ApiClient(configuration))
pnft_api = PnftApi(openapi_client.ApiClient(configuration))
vnft_merchant_api = VnftMerchantApi(openapi_client.ApiClient(configuration))
vgateway_api = VgatewayApi(openapi_client.ApiClient(configuration))

config = dotenv_values()

system_address = config['system_address']
system_public_key = config['system_public_key']
system_private_key = config['system_private_key']

alice_address = config['alice_address']
alice_public_key = config['alice_public_key']
alice_private_key = config['alice_private_key']

vnft_address = config['vnft_address']
vnft_bank_address = config['vnft_bank_address']
pnft_address = config['pnft_address']
vnft_merchant_address = config['vnft_merchant_address']

token_address = config['token_address']
wbtc_token_address = config['wbtc_token_address']
vgateway_address = config['vgateway_address']

def wait_transaction(transaction_hash):
    while True:
        receipt = (
            fixed_api.post_transaction_get_receipt_fixed_transaction_get_receipt_post(
                FixedRequest(param=transaction_hash)
            )
        )
        if receipt["message"] != "Transaction pending in mempool":
            return receipt
        print(receipt, end="\r")
        time.sleep(1)

