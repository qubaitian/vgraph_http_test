from openapi_client.models.exchange0_request import Exchange0Request
from openapi_client.models.exchange1_request import Exchange1Request
from openapi_client.models.sell_request import SellRequest
from openapi_client.models.buy_request import BuyRequest
from test.local_api import vnft_bank_api
from openapi_client.models.swaggerapi_swagger_page_owner_request2 import (
    SwaggerapiSwaggerPageOwnerRequest2,
)
from test.local_api import (
    vnft_bank_address,
    vnft_address,
    alice_private_key,
    pnft_address,
    wait_transaction,
    system_private_key,
)


def vnft_bank_owner(smart_contract_address, token_id):
    res = vnft_bank_api.post_owner_vnft_bank_owner_post(
        SwaggerapiSwaggerPageOwnerRequest2(
            contract_address=vnft_bank_address,
            smart_contract_address=smart_contract_address,
            token_id=token_id,
        )
    )
    print(res)


def exchange():
    res = vnft_bank_api.post_exchange0_vnft_bank_exchange0_post(
        Exchange0Request(
            contract_address=vnft_bank_address,
            smart_contract_address0=vnft_address,
            token_id0="0",
            smart_contract_address1=pnft_address,
            token_id1="0",
            privatekey=alice_private_key,
            fuel=10000000,
        )
    )
    print(res)
    receipt = wait_transaction(res["transaction_hash"])
    print(receipt)

    res = vnft_bank_api.post_exchange1_vnft_bank_exchange1_post(
        Exchange1Request(
            contract_address=vnft_bank_address,
            smart_contract_address0=vnft_address,
            token_id0="0",
            smart_contract_address1=pnft_address,
            token_id1="0",
            privatekey=system_private_key,
            fuel=10000000,
        )
    )
    print(res)
    receipt = wait_transaction(res["transaction_hash"])
    print(receipt)

def sell_vnft_to_bank():
    res = vnft_bank_api.post_sell_vnft_bank_sell_post(
        SellRequest(
            contract_address=vnft_bank_address,
            smart_contract_address=vnft_address,
            token_id="0",
            price=100,
            privatekey=alice_private_key,
            fuel=10000000,
        )
    )
    print(res)
    receipt = wait_transaction(res["transaction_hash"])
    print(receipt)

def buy_vnft_from_bank():
    res = vnft_bank_api.post_buy_vnft_bank_buy_post(
        BuyRequest(
            contract_address=vnft_bank_address,
            smart_contract_address=vnft_address,
            token_id="0",
            price=1,
            privatekey=alice_private_key,
            fuel=10000000,
        )
    )
    print(res)
    receipt = wait_transaction(res["transaction_hash"])
    print(receipt)
