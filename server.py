from typing import Union

from fastapi import FastAPI
import uvicorn

from test.local_api import vgateway_api, vgateway_address
from openapi_client.models.is_exists_request import IsExistsRequest
from gemmerlib.wallet import GemmerWallet
import json
from test.local_api import wait_transaction, vgateway_api, vgateway_address, system_private_key, token_api, wbtc_token_address, alice_address
from openapi_client.models.swaggerapi_swagger_page_deposit_request2 import SwaggerapiSwaggerPageDepositRequest2
from openapi_client.models.balance_request import BalanceRequest

app = FastAPI()


@app.get("/tx/{tx_id}")
def get_tx(tx_id: str):
    res = vgateway_api.post_is_exists_vgateway_is_exists_post(
        IsExistsRequest(
            contract_address=vgateway_address,
            transaction_id=tx_id,
        )
    )
    if res['result'] != 'not found':
        return res['result']
    
    _MNEMONIC = "correct horse battery staple"
    wallet = GemmerWallet("bitcoin")
    address = wallet.address(wallet.wifkey(_MNEMONIC))
    target_address = '172v23ad1Tx79uv4T3ex1HoG62UMHGeodU'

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

    res = token_api.post_balance_token_balance_post(
        BalanceRequest(
            contract_address=wbtc_token_address,
            address=alice_address
        )
    )
    print(res)
    return res
    
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)