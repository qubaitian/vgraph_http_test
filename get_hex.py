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
utxos = [u for u in utxos if u['address'] == sender_address]
if not utxos:
    raise ValueError("发送地址没有可用的 UTXO")

# 构建交易
tx = Transaction(network='signet')

# 添加 UTXO 作为输入（必须传入 keys）
utxo = utxos[-1]
try:
    utxo_tx = service.gettransaction(utxo['txid'])
    utxo_output = utxo_tx.outputs[utxo['output_n']]
    locking_script = utxo_output.lock_script
except:
    locking_script = None

tx.add_input(
    prev_txid=utxo['txid'], 
    output_n=utxo['output_n'], 
    value=utxo['value'], 
    address=utxo['address'],
    keys=key,  # 必须传入密钥用于签名
    locking_script=locking_script  # 传入锁定脚本
)

# 添加接收方输出
amount_satoshi = 500
tx.add_output(value=amount_satoshi, address=recipient_address)
# 添加 OP_RETURN 输出
op_return_data = b'0xaa856fcce9ef0fff5a20a97d488760f98151587b00716fabb3'

# 构建 OP_RETURN 脚本
# 格式：OP_RETURN (0x6a) + 数据长度（1字节） + 数据
lock_script = b'\x6a' + bytes([len(op_return_data)]) + op_return_data

# 添加输出（value 必须为 0）
tx.add_output(value=0, lock_script=lock_script)

# 计算找零
total_input = utxos[-1]['value']

estimated_size = tx.estimate_size() + 31
print(f"估计交易大小: {estimated_size} vB")
fee_rate = 1  # sat/vB (Signet 测试网)
fee = estimated_size * fee_rate

change = total_input - amount_satoshi - fee

if change < 0:
    raise ValueError("UTXO不足以支付转账+手续费")

# 添加找零输出
if change > 0:
    tx.add_output(value=change, address=sender_address)

# 签名交易（传入密钥）
tx.sign(key)  # 必须传入密钥

# 验证交易
if not tx.verify():
    print("⚠️  警告：交易验证失败")
else:
    print("✅ 交易验证通过")

estimated_size = tx.estimate_size() 
print(f"添加找零后，估计交易大小: {estimated_size} vB")

# 获取原始交易 hex
raw_tx_hex = tx.raw_hex()  # 使用 raw_hex() 而不是 as_hex()
print(f"\n交易 ID: {tx.txid}")
print(f"原始交易 hex:")
print(raw_tx_hex)

result = service.sendrawtransaction(raw_tx_hex)
print(f"交易已发送! TXID: {result}")
