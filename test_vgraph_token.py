from py_vgraph.client import VGraphClient
from py_vgraph.wallet import Wallet
from py_vgraph.transaction import TransactionBuilder
from py_vgraph.encoding import bytes_to_hex
import time
import json


def balance():
    tcp_url = "localhost:9877"
    tcp_client = VGraphClient.connect(tcp_url)

    result = tcp_client.query_contract(
        contract_address="0xfa7cf7e91ea12d5dad5669d13f9782923f072417e2aafe38b6dfdb889f99831d",
        function_name="balance",
        params=['0xdec8b8fc2831c0b13286ce322dd8ca0d2b2f643a00d3733a06'],
    )

    print(result)

def issue():
    tcp_url = "localhost:9877"
    tcp_client = VGraphClient.connect(tcp_url)

    # create a wallet, create a transaction, sign the transaction, send the transaction
    wallet = Wallet()
    wallet.import_keypair(
        "main",
        "0x0cf9455dbbb7b26ff02fe76d25f228b0eee8d077f8d6ea786c0cefbd2a91480731729d4ec734c5198f72c9ccda9e0bd62ed512ee3e8b526b35d6db147d9d12a5",
    )
    wallet.set_default_keypair("main")

    builder = TransactionBuilder(sender=wallet.get_default_keypair().address())

    transaction = builder.build_execute_contract_tx(
        contract_address="0xfa7cf7e91ea12d5dad5669d13f9782923f072417e2aafe38b6dfdb889f99831d",
        function_name="issue",
        parameters=['0xdec8b8fc2831c0b13286ce322dd8ca0d2b2f643a00d3733a06', 3333],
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
    time.sleep(15)
    receipt = tcp_client.get_transaction_receipt(transaction_hash)
    print("\n=== Transaction Receipt ===")
    print(json.dumps(receipt, indent=2))
    

if __name__ == "__main__":
    balance()
    issue()
    balance()