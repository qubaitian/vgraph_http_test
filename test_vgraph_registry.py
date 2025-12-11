import requests
import time

from py_vgraph.client import VGraphClient

from dotenv import set_key, dotenv_values

config = dotenv_values()
system_private_key = config['system_private_key']
current_btc_address = config['current_btc_address']

def registry():
    tcp_url = "localhost:9877"
    tcp_client = VGraphClient.connect(tcp_url)

    # register token contract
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

    while True:
        receipt = tcp_client.get_transaction_receipt(token_response.json()["transaction_hash"])
        if receipt["message"] != "Transaction pending in mempool":
            break
        print(receipt, end="\r")
        time.sleep(1)

    wbtc_token_address = receipt["receipt"]["op_result"]["contract_address"]
    
    set_key(
        ".env",
        "wbtc_token_address",
        wbtc_token_address,
        quote_mode="never",
    )

    # register vgateway contract
    url = "http://localhost:9878/fixed/register_contract"
    payload = {
        "contractSourceUrl": "eee",
        "upgradable": "true",
        "reproducibleBuild": "true",
        "constructorParameters": f"{wbtc_token_address},{current_btc_address}",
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
    while True:
        receipt = tcp_client.get_transaction_receipt(vgateway_response.json()["transaction_hash"])
        if receipt["message"] != "Transaction pending in mempool":
            break
        print(receipt, end="\r")
        time.sleep(1)

    vgateway_address = receipt["receipt"]["op_result"]["contract_address"]
    
    set_key(
        ".env",
        "vgateway_address",
        vgateway_address,
        quote_mode="never",
    )

    return wbtc_token_address, vgateway_address

if __name__ == "__main__":
    registry()