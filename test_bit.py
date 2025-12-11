from bitcoinlib.wallets import Wallet, wallet_delete_if_exists

# 删除已存在的钱包（如果存在）
wallet_delete_if_exists("test_taproot_wallet", force=True)
print("钱包已删除")

# 创建新钱包
w = Wallet.create("test_taproot_wallet", network="testnet")
key = w.get_key()
print(key.address)
print(key.wif)

# tb1qkn7sc4xnum77ad9ukg8pjm89hys7mkjszqsxzc
# vprv9PvECD2tUnpjNKo7auMH89dBAgBJ2xhMRdXvYfUMftWgbYBKJ2vBGtgksADGU4iEQ2WNJSeQsrdUVZWyx3i7roM33KDXhiBRTUEFeC3DSJC

# tb1qf439nv7vajskx8yse55xzj5hvwzv3e7vl7e6rz
# vprv9PoP6rBV5ADsrQw2bg6rEczDdFa5XvUpf8ZLz9cgiHhGuzEvRwwuKAykeuDtTtb2FH3oszGYLSBkdkCKQmGPgLUaYTS3Bnv6c1xgkjMo2Zt
