from py_vgraph.client import VGraphClient
from py_vgraph.wallet import Wallet
from py_vgraph.transaction import TransactionBuilder
from py_vgraph.encoding import bytes_to_hex
import time
import json

from dotenv import dotenv_values
config = dotenv_values()

wbtc_token_address = config['wbtc_token_address']
system_address = config['system_address']
alice_address = config['alice_address']
system_private_key = config['system_private_key']

def test_balance():
    tcp_url = "localhost:9877"
    tcp_client = VGraphClient.connect(tcp_url)

    result = tcp_client.query_contract(
        contract_address=wbtc_token_address,
        function_name="balance",
        params=[alice_address],
    )

    print(result)

def issue():
    tcp_url = "localhost:9877"
    tcp_client = VGraphClient.connect(tcp_url)

    wallet = Wallet()
    wallet.import_keypair(
        "main",
        system_private_key,
    )
    wallet.set_default_keypair("main")

    builder = TransactionBuilder(sender=wallet.get_default_keypair().address())

    transaction = builder.build_execute_contract_tx(
        contract_address=wbtc_token_address,
        function_name="issue",
        parameters=[system_address, 3333],
        fuel=1000000,
    )

    wallet.sign_transaction(
        transaction, keypair_id="main", timestamp=int(time.time_ns())
    )

    print(transaction.to_json())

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
    print("\n=== Transaction Receipt ===")
    print(json.dumps(receipt, indent=2))
