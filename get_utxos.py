from bitcoinlib.wallets import Wallet
from bitcoinlib.transactions import Transaction, Output
from bitcoinlib.keys import Address
from bitcoinlib.wallets import Wallet, wallet_delete_if_exists
from bitcoinlib.services.services import Service
from bitcoinlib.keys import HDKey

# 创建或加载一个钱包（Signet 网络）
wallet_delete_if_exists("my_wallet", force=True)
w = Wallet.create("my_wallet", network="signet")

# 导入私钥到钱包
wif = "vprv9PvECD2tUnpjNKo7auMH89dBAgBJ2xhMRdXvYfUMftWgbYBKJ2vBGtgksADGU4iEQ2WNJSeQsrdUVZWyx3i7roM33KDXhiBRTUEFeC3DSJC"
key = w.import_key(wif)

key =HDKey.from_wif(wif, network='signet')
# 设置发送方和接收方地址
sender_address = 'tb1qkn7sc4xnum77ad9ukg8pjm89hys7mkjszqsxzc'
recipient_address = 'tb1qf439nv7vajskx8yse55xzj5hvwzv3e7vl7e6rz'

# 获取未花费交易输出（UTXO）
service = Service(network='signet', timeout=60, max_errors=5)
utxos = service.getutxos(sender_address)
print(utxos)