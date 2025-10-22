from test.local_api import token_api, system_private_key
from openapi_client.models.balance_request import BalanceRequest
from test.local_api import wbtc_token_address, alice_address
from test.vtoken.wbtctoken import registry_token
from openapi_client.models.swaggerapi_swagger_page_issue_request1 import SwaggerapiSwaggerPageIssueRequest1
import json
import time
from gemmerlib.wallet import GemmerWallet
from test.local_api import wait_transaction

def test_registry_token():
    registry_token()


def test_token():
    res = token_api.post_issue_token_issue_post(
        SwaggerapiSwaggerPageIssueRequest1(
            contract_address=wbtc_token_address,
            address=alice_address,
            fuel=1000000000,
            amount=1000000000,
            privatekey=system_private_key
        )
    )
    print(res)
    print(f"wbtc token balance of alice")
    res = token_api.post_balance_token_balance_post(
        BalanceRequest(
            contract_address=wbtc_token_address,
            address=alice_address
        )
    )
    print(res)

def test_gateway_demo():

    _MNEMONIC = "correct horse battery staple"
    wallet = GemmerWallet("bitcoin")
    address = wallet.address(wallet.wifkey(_MNEMONIC))
    print(address)

    target_address = '172v23ad1Tx79uv4T3ex1HoG62UMHGeodU'

    # jsonrpc = {
    #     "jsonrpc": "2.0",
    #     "id": "gemmer",
    #     "method": "blockchain.headers.subscribe",
    #     "params": [],
    # }
    # request = json.dumps(jsonrpc) + "\n"
    # client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # tcp socket

    # wallet.COIN.client.request("blockchain.headers.subscribe", [])
    print(wallet.COIN.client.request("blockchain.scripthash.get_balance", [wallet.scripthash(target_address)]))
    # tx_list_rep = wallet.COIN.client.request("blockchain.scripthash.get_history", [wallet.scripthash(target_address)])
    # print(json.dumps(tx_list_rep, indent=4))

    # tx_hash =tx_list_rep['result'][0]['tx_hash']

    tx_content = wallet.tx('1e72b1a6f76aad087c5e5b782971fa5230a7dbadfb417e66e5dc8dda8427fea6')
    print(json.dumps(tx_content, indent=4))

    while True:
        vout = tx_content['result']['vout']
        for out in vout:
            if out['scriptPubKey']['address'] == target_address:
                print(out['value'])
                print(f"before issue")
                res = token_api.post_balance_token_balance_post(
                    BalanceRequest(
                        contract_address=wbtc_token_address,
                        address=alice_address
                    )
                )
                print(res)
                wbtc_amount = int(out['value'] * 100000000)
                res = token_api.post_issue_token_issue_post(
                    SwaggerapiSwaggerPageIssueRequest1(
                        contract_address=wbtc_token_address,
                        address=alice_address,
                        fuel=1000000000,
                        amount=wbtc_amount,
                        privatekey=system_private_key
                    )
                )
                print(res)
                receipt = wait_transaction(res["transaction_hash"])
                print(receipt)
                print(f"wbtc token balance of alice after issue")
                res = token_api.post_balance_token_balance_post(
                    BalanceRequest(
                        contract_address=wbtc_token_address,
                        address=alice_address
                    )
                )
                print(res)
        time.sleep(10)
            