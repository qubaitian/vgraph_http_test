from test.local_api import alice_private_key, wait_transaction, fixed_api, system_private_key
import requests
from dotenv import set_key

def test_registry():
    res = registry_wbtc_token_contract()

    receipt = wait_transaction(res.json()["transaction_hash"])
    print(receipt)

    wbtc_token_address = receipt["receipt"]["op_result"]["contract_address"]
    set_key(
        ".env",
        "wbtc_token_address",
        wbtc_token_address,
        quote_mode="never",
    )

    vgateway_response = registry_vgateway(wbtc_token_address)

    vgateway_receipt = wait_transaction(vgateway_response.json()["transaction_hash"])
    print(vgateway_receipt)

    set_key(
        ".env",
        "vgateway_address",
        vgateway_receipt["receipt"]["op_result"]["contract_address"],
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


def registry_vgateway(wbtc_token_address):
    url = "http://localhost:9878/fixed/register_contract"
    payload = {
        "contractSourceUrl": "eee",
        "upgradable": "true",
        "reproducibleBuild": "true",
        "constructorParameters": f"{wbtc_token_address},172v23ad1Tx79uv4T3ex1HoG62UMHGeodU",
        "fuel": "10000000",
        "gitCommitHash": "eeee",
        "signatures": "",
        "privatekey": system_private_key,
    }
    files = [
        (
            "contractHexBytecode",
            (
                "vgateway.wasm",
                open("/Users/qubaitian/vgraph/contract/base/vgateway.wasm", "rb"),
                "application/octet-stream",
            ),
        )
    ]
    headers = {"accept": "application/json"}
    vgateway_response = requests.request("POST", url, headers=headers, data=payload, files=files)
    return vgateway_response
