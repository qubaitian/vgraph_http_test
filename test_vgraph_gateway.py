from py_vgraph.client import VGraphClient
from py_vgraph.wallet import Wallet
from py_vgraph.transaction import TransactionBuilder
from py_vgraph.encoding import bytes_to_hex
import time
import json

from dotenv import dotenv_values
config = dotenv_values()

vgateway_address = config['vgateway_address']
system_address = config['system_address']
system_private_key = config['system_private_key']

def test_get_current_address():
    tcp_url = "localhost:9877"  
    tcp_client = VGraphClient.connect(tcp_url)

    result = tcp_client.query_contract(
        contract_address=vgateway_address,
        function_name="get_current_address",
        params=[],
    )
    # 解析 result 中的 JSON 字符串
    result_data = json.loads(result['result'])
    current_address = result_data['current_address']
    print(f"current_address: {current_address}")

def test_is_exists():
    tcp_url = "localhost:9877"
    tcp_client = VGraphClient.connect(tcp_url)

    result = tcp_client.query_contract(
        contract_address=vgateway_address,
        function_name="is_exists",
        params=['2182365c761fd17c25cf93cc1ec2de31fb1d0effd8ab53d02414724ab9205200'],
    )
    print(result)
