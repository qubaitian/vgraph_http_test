from dotenv import dotenv_values
import time
import json

from py_vgraph.client import VGraphClient
from py_vgraph.encoding import bytes_to_hex
from py_vgraph.wallet import Wallet
from py_vgraph.transaction import TransactionBuilder

from bitcoinlib.services.services import Service
from util import parse_op_return


config = dotenv_values()
vgateway_address = config['vgateway_address']
system_private_key = config['system_private_key']

def deamon():
    tcp_url = "localhost:9877"
    tcp_client = VGraphClient.connect(tcp_url)
    service = Service(network='signet', timeout=30, max_errors=5)

    result = tcp_client.query_contract(
        contract_address=vgateway_address,
        function_name="get_current_address",
        params=[],
    )
    result_data = json.loads(result['result'])
    current_btc_address = result_data['current_address']

    transactions = service.gettransactions(current_btc_address)

    for tx in transactions:
        tx = json.loads(tx.as_json())
        print(tx['txid'])

        from_address = None
        wbtc_amount = None
        for out in tx['outputs']:
            if out['script_type'] == 'nulldata':
                from_address = parse_op_return(out['script'])
                continue
            if out['address'] == current_btc_address:
                wbtc_amount = int(out['value'] * 100000000)
                continue
        if from_address is None or wbtc_amount is None:
            print(f"from_address or wbtc_amount is None: {tx['txid']}")
            continue
        result = tcp_client.query_contract(
            contract_address=vgateway_address,
            function_name="is_exists",
            params=[tx['txid']],
        )
        if 'already exists' in result['result']:
            print(f"transaction already exists: {tx['txid']}")
            continue
        print(f"txid: {tx['txid']}, from_address: {from_address}, current_btc_address: {current_btc_address}, wbtc_amount: {wbtc_amount}")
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
            parameters=[tx['txid'], from_address, current_btc_address, wbtc_amount],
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


if __name__ == "__main__":
    deamon()