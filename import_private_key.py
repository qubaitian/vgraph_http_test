# tb1qkn7sc4xnum77ad9ukg8pjm89hys7mkjszqsxzc
# vprv9PvECD2tUnpjNKo7auMH89dBAgBJ2xhMRdXvYfUMftWgbYBKJ2vBGtgksADGU4iEQ2WNJSeQsrdUVZWyx3i7roM33KDXhiBRTUEFeC3DSJC

# tb1qf439nv7vajskx8yse55xzj5hvwzv3e7vl7e6rz
# vprv9PoP6rBV5ADsrQw2bg6rEczDdFa5XvUpf8ZLz9cgiHhGuzEvRwwuKAykeuDtTtb2FH3oszGYLSBkdkCKQmGPgLUaYTS3Bnv6c1xgkjMo2Zt

from bitcoinlib.wallets import Wallet, wallet_delete_if_exists

from bitcoinlib.keys import Key
from bitcoinlib.transactions import Transaction
from bitcoinlib.services.services import Service
# 创建或打开钱包
wallet_delete_if_exists("my_wallet", force=True)
wallet = Wallet.create("my_wallet", network="signet")

# 导入私钥到钱包
wif = "vprv9PvECD2tUnpjNKo7auMH89dBAgBJ2xhMRdXvYfUMftWgbYBKJ2vBGtgksADGU4iEQ2WNJSeQsrdUVZWyx3i7roM33KDXhiBRTUEFeC3DSJC"
key = wallet.import_key(wif)
print(f"发送地址: {key.address}")

print(wallet.wif())

wallet.send_to(key.address, 500, network="signet")