from test.local_api import alice_private_key, wait_transaction, fixed_api, system_private_key
import requests
from dotenv import set_key


def registry_nft():
    vnft_response = registry_vnft()
    vnft_bank_response = registry_vnft_bank()
    pnft_response = registry_pnft()

    vnft_receipt = wait_transaction(vnft_response.json()["transaction_hash"])
    print(vnft_receipt)
    vnft_bank_receipt = wait_transaction(vnft_bank_response.json()["transaction_hash"])
    print(vnft_bank_receipt)
    pnft_receipt = wait_transaction(pnft_response.json()["transaction_hash"])
    print(pnft_receipt)

    set_key(
        ".env",
        "vnft_address",
        vnft_receipt["receipt"]["op_result"]["contract_address"],
        quote_mode="never",
    )

    set_key(
        ".env",
        "vnft_bank_address",
        vnft_bank_receipt["receipt"]["op_result"]["contract_address"],
        quote_mode="never",
    )

    set_key(
        ".env",
        "pnft_address",
        pnft_receipt["receipt"]["op_result"]["contract_address"],
        quote_mode="never",
    )

def registry_pnft():
    url = "http://localhost:9878/fixed/register_contract"
    payload = {
        "contractSourceUrl": "eee",
        "upgradable": "true",
        "reproducibleBuild": "true",
        "constructorParameters": "primecoin,primecoin,10",
        "fuel": "10000000",
        "gitCommitHash": "eeee",
        "signatures": "",
        "privatekey": system_private_key,
    }
    files = [
        (
            "contractHexBytecode",
            (
                "pnft.wasm",
                open("/Users/qubaitian/vgraph/contract/base/pnft.wasm", "rb"),
                "application/octet-stream",
            ),
        )
    ]
    headers = {"accept": "application/json"}
    pnft_response = requests.request("POST", url, headers=headers, data=payload, files=files)
    return pnft_response

def registry_vnft():

    url = "http://localhost:9878/fixed/register_contract"

    payload = {
        "contractSourceUrl": "string",
        "upgradable": "true",
        "reproducibleBuild": "true",
        "constructorParameters": "qqq,btcs",
        "fuel": "10000000",
        "gitCommitHash": "string",
        "privatekey": alice_private_key,
        "publicKeys": "",
    }
    
    files = [
        (
            "contractHexBytecode",
            (
                "vnft.wasm",
                open("/Users/qubaitian/vgraph/contract/base/vnft.wasm", "rb"),
                "application/octet-stream",
            ),
        )
    ]
    headers = {"accept": "application/json"}

    response = requests.request("POST", url, headers=headers, data=payload, files=files)

    print(response.text)

    return response

def registry_vnft_bank():
    url = "http://localhost:9878/fixed/register_contract"

    payload = {
        "contractSourceUrl": "eee",
        "upgradable": "true",
        "reproducibleBuild": "true",
        "constructorParameters": "",
        "gitCommitHash": "eeee",
        "signatures": "",
        "privatekey": alice_private_key,
        "publicKeys": "",
        "fuel": "1000000",
    }
    files = [
        (
            "contractHexBytecode",
            (
                "vnft_bank.wasm",
                open("/Users/qubaitian/vgraph/contract/base/vnft_bank.wasm", "rb"),
                "application/octet-stream",
            ),
        )
    ]
    headers = {"accept": "application/json"}
    vnft_bank_response = requests.request(
        "POST", url, headers=headers, data=payload, files=files
    )

    return vnft_bank_response