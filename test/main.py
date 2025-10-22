from gemmerlib.wallet import GemmerWallet
import json
import time
import socket
from local_api import token_api, system_private_key, wbtc_token_address, alice_address
from openapi_client.models.swaggerapi_swagger_page_issue_request1 import SwaggerapiSwaggerPageIssueRequest1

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
    time.sleep(10)
        