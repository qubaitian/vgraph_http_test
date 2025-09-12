from test.local_api import vnft_merchant_api
from openapi_client.models.buy_request import BuyRequest
from openapi_client.models.sell_request import SellRequest
import requests
from dotenv import set_key
from test.local_api import (
    vnft_merchant_address,
    alice_private_key,
    vnft_address,
    wait_transaction,
    system_private_key
)

def registry_merchant():
    url = "http://localhost:9878/fixed/register_contract"
    payload = {
        "contractSourceUrl": "eee",
        "upgradable": "true",
        "reproducibleBuild": "true",
        "constructorParameters": "",
        "fuel": "10000000",
        "gitCommitHash": "eeee",
        "signatures": "",
        "privatekey": system_private_key,
    }
    files = [
        (
            "contractHexBytecode",
            (
                "vnft_merchant.wasm",
                open("/Users/qubaitian/vgraph/contract/base/vnft_merchant.wasm", "rb"),
                "application/octet-stream",
            ),
        )
    ]
    headers = {"accept": "application/json"}
    vnft_merchant_response = requests.request("POST", url, headers=headers, data=payload, files=files)
    vnft_receipt = wait_transaction(vnft_merchant_response.json()["transaction_hash"])
    print(vnft_receipt)

    set_key(
        ".env",
        "vnft_merchant_address",
        vnft_receipt["receipt"]["op_result"]["contract_address"],
        quote_mode="never",
    )

def sell_to_merchant():
    res = vnft_merchant_api.post_sell_vnft_merchant_sell_post(
        SellRequest(
            contract_address=vnft_merchant_address,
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

def buy_from_merchant():
    res = vnft_merchant_api.post_buy_vnft_merchant_buy_post(
        BuyRequest(
            contract_address=vnft_merchant_address,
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