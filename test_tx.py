from bitcoinlib.services.services import Service
from dotenv import dotenv_values
# 连接到 testnet4 或 signet
# 使用 testnet: network='testnet'
# 使用 signet: network='signet'

config = dotenv_values()

service = Service(network='signet', timeout=30, max_errors=5)

# 替换为你要查询的交易哈希
txid = '2182365c761fd17c25cf93cc1ec2de31fb1d0effd8ab53d02414724ab9205200'

# 查询交易
tx_info = service.gettransaction(txid)

print(tx_info.as_json())
# save to file
with open('tx_info.json', 'w') as f:
    f.write(tx_info.as_json())
