from fastapi import FastAPI
import uvicorn

from dotenv import dotenv_values
from bitcoinlib.services.services import Service
from util import parse_op_return
from py_vgraph.client import VGraphClient
from py_vgraph.wallet import Wallet
from py_vgraph.transaction import TransactionBuilder
from py_vgraph.encoding import bytes_to_hex

import time
import json

app = FastAPI()

config = dotenv_values()

system_private_key = config['system_private_key']
wbtc_token_address = config['wbtc_token_address']
vgateway_address = config['vgateway_address']


@app.get("/tx/{tx_id}")
def get_tx(tx_id: str):
    tcp_url = "localhost:9877"
    tcp_client = VGraphClient.connect(tcp_url)
    service = Service(network='signet', timeout=30, max_errors=5)

    result = tcp_client.query_contract(
        contract_address=vgateway_address,
        function_name="is_exists",
        params=[tx_id],
    )
    if 'already exists' in result['result']:
        return {"message": "Transaction already exists"}

    result = tcp_client.query_contract(
        contract_address=vgateway_address,
        function_name="get_current_address",
        params=[],
    )
    # 解析 result 中的 JSON 字符串
    result_data = json.loads(result['result'])
    current_address = result_data['current_address']

    # 查询交易
    tx_info = service.gettransaction(tx_id)

    tx_info = tx_info.as_json()
    tx_info = json.loads(tx_info)
    print(f"tx_info: {tx_info['txid']}")

    vout = tx_info['outputs']
    for out in vout:
        if out['script_type'] == 'nulldata':
            from_address = parse_op_return(out['script'])
            continue
        if out['address'] == current_address:
            wbtc_amount = int(out['value'] * 100000000)
            continue

    if from_address is None or wbtc_amount is None:
        return {"message": "From address or WBTCAmount is None"}
    print(f"txid: {tx_id}, from_address: {from_address}, current_address: {current_address}, wbtc_amount: {wbtc_amount}")
    
    wallet = Wallet()
    wallet.import_keypair(
        "main",
        system_private_key,
    )
    wallet.set_default_keypair("main")

    builder = TransactionBuilder(sender=wallet.get_default_keypair().address())

    transaction = builder.build_execute_contract_tx(
        contract_address=vgateway_address,
        function_name="deposit",
        parameters=[tx_id, from_address, current_address, wbtc_amount],
        fuel=1000000,
    )

    wallet.sign_transaction(
        transaction, keypair_id="main", timestamp=int(time.time_ns())
    )

    result = tcp_client.send_raw_transaction(transaction.to_json())
    transaction_hash = bytes_to_hex(transaction.hash())
    print(f"transaction sent: {transaction_hash}, result: {result}")

    # get the transaction receipt
    print("waiting for transaction to be confirmed...")
    while True:
        receipt = tcp_client.get_transaction_receipt(transaction_hash)
        if receipt["message"] != "Transaction pending in mempool":
            break
        print(receipt, end="\r")
        time.sleep(1)

    return receipt


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
