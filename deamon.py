from test.local_api import system_private_key
from test.local_api import alice_address
import json

from gemmerlib.wallet import GemmerWallet
from test.local_api import wait_transaction
from test.local_api import vgateway_api, vgateway_address
from openapi_client.models.swaggerapi_swagger_page_deposit_request2 import SwaggerapiSwaggerPageDepositRequest2

def deamon():
    _MNEMONIC = "correct horse battery staple"
    wallet = GemmerWallet("bitcoin")
    address = wallet.address(wallet.wifkey(_MNEMONIC))
    print(address)
    target_address = '172v23ad1Tx79uv4T3ex1HoG62UMHGeodU'


    tx_list_rep = wallet.COIN.client.request("blockchain.scripthash.get_history", [wallet.scripthash(target_address)])
    print(json.dumps(tx_list_rep, indent=4))
    for tx in tx_list_rep['result']:
        tx_id = tx['tx_hash']
        tx_content = wallet.tx(tx_id)
        print(json.dumps(tx_content, indent=4))

        vout = tx_content['result']['vout']
        for out in vout:
            if out['scriptPubKey']['address'] == target_address:
                wbtc_amount = int(out['value'] * 100000000)
                res = vgateway_api.post_deposit_vgateway_deposit_post(
                    SwaggerapiSwaggerPageDepositRequest2(
                        contract_address=vgateway_address,
                        transaction_id=tx_id,
                        sender_address=alice_address,
                        receiver_address='172v23ad1Tx79uv4T3ex1HoG62UMHGeodU',
                        amount=wbtc_amount,
                        fuel=100000000,
                        privatekey=system_private_key,
                    )
                )
                print(res)
                receipt = wait_transaction(res["transaction_hash"])
                print(receipt)

    print(res)

if __name__ == "__main__":
    deamon()