from test.local_api import alice_address, vgateway_api, vgateway_address, system_private_key, wait_transaction, token_api, wbtc_token_address
from openapi_client.models.get_current_address_request import GetCurrentAddressRequest
from openapi_client.models.swaggerapi_swagger_page_deposit_request2 import SwaggerapiSwaggerPageDepositRequest2
from openapi_client.models.balance_request import BalanceRequest

def test_vgateway_get_current_address():
    res = vgateway_api.post_get_current_address_vgateway_get_current_address_post(
        GetCurrentAddressRequest(
            contract_address=vgateway_address,
        )
    )
    print(res)

def test_deposit():
    res = vgateway_api.post_deposit_vgateway_deposit_post(
        SwaggerapiSwaggerPageDepositRequest2(
            contract_address=vgateway_address,
            transaction_id="2",
            sender_address=alice_address,
            receiver_address='172v23ad1Tx79uv4T3ex1HoG62UMHGeodU',
            amount=10,
            fuel=100000000,
            privatekey=system_private_key,
        )
    )
    print(res)
    receipt = wait_transaction(res["transaction_hash"])
    print(receipt)

    res = token_api.post_balance_token_balance_post(
        BalanceRequest(
            contract_address=wbtc_token_address,
            address=alice_address
        )
    )
    print(res)

def test_alice_deposit():
    res = token_api.post_balance_token_balance_post(
        BalanceRequest(
            contract_address=wbtc_token_address,
            address=alice_address
        )
    )
    print(res)