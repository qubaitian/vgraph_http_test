from test.local_api import alice_private_key, wait_transaction, fixed_api, system_private_key
import requests
from dotenv import set_key


def registry_token():
    res = registry_wbtc_token_contract()

    receipt = wait_transaction(res.json()["transaction_hash"])
    print(receipt)

    set_key(
        ".env",
        "wbtc_token_address",
        receipt["receipt"]["op_result"]["contract_address"],
        quote_mode="never",
    )


def registry_wbtc_token_contract():
    url = "http://localhost:9878/fixed/register_contract"
    payload = {
        "contractSourceUrl": "eee",
        "upgradable": "true",
        "reproducibleBuild": "true",
        "constructorParameters": "wbtc",
        "fuel": "10000000",
        "gitCommitHash": "eeee",
        "signatures": "",
        "privatekey": system_private_key,
    }
    files = [
        (
            "contractHexBytecode",
            (
                "token.wasm",
                open("/Users/qubaitian/vgraph/contract/base/token.wasm", "rb"),
                "application/octet-stream",
            ),
        )
    ]
    headers = {"accept": "application/json"}
    token_response = requests.request("POST", url, headers=headers, data=payload, files=files)
    return token_response


