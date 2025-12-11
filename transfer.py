from bitcoinlib.transactions import Transaction
from bitcoinlib.services.services import Service
from bitcoinlib.keys import HDKey
import requests

# 创建配置好的 Service
service = Service(network='signet', timeout=60, max_errors=5)

# 从 HD WIF 创建 HDKey 对象
wif = "vprv9PvECD2tUnpjNKo7auMH89dBAgBJ2xhMRdXvYfUMftWgbYBKJ2vBGtgksADGU4iEQ2WNJSeQsrdUVZWyx3i7roM33KDXhiBRTUEFeC3DSJC"
key = HDKey.from_wif(wif, network='signet')
print(f"发送地址: {key.address()}")

# 接收地址和金额
recipient_address = "tb1qf439nv7vajskx8yse55xzj5hvwzv3e7vl7e6rz"
amount = 500

# 获取 UTXO
utxos = service.getutxos(key.address())
if not utxos:
    print("没有可用的 UTXO")
else:
    utxo = utxos[0]
    print(f"使用 UTXO: {utxo['txid']}:{utxo['output_n']}, 价值: {utxo['value']} sats")
    
    # 创建空交易
    tx = Transaction(network='signet')
    
    # 添加输入
    tx.add_input(
        prev_txid=utxo['txid'],
        output_n=utxo['output_n'],
        keys=key,
        value=utxo['value']
    )
    
    # 添加输出
    tx.add_output(value=amount, address=recipient_address)
    
    # 计算并添加找零
    change = utxo['value'] - amount - 200  # 减去估算费用
    if change > 0:
        tx.add_output(value=change, address=key.address())
    
    # 签名
    tx.sign(key)
    
    # 验证交易
    if not tx.verify():
        print("❌ 交易验证失败！")
        print(f"输入数量: {len(tx.inputs)}")
        print(f"输出数量: {len(tx.outputs)}")
        for i, inp in enumerate(tx.inputs):
            print(f"输入 {i}: 签名数量={len(inp.signatures)}, witness数量={len(inp.witnesses)}")
    else:
        print("✅ 交易验证通过")
    
    # 获取原始交易 hex（确保包含 witness）
    raw_tx_hex = tx.raw_hex()
    print(f"交易 ID: {tx.txid}")
    print(f"交易大小: {len(raw_tx_hex) // 2} 字节")
    
    # 检查交易是否完整
    if len(raw_tx_hex) < 200:  # 一个有效的交易应该至少有200个字符
        print("⚠️  警告：交易 hex 似乎太短，可能不完整")
        print(f"实际长度: {len(raw_tx_hex)} 字符")
    
    # 尝试使用 Service 发送
    try:
        result = service.sendrawtransaction(raw_tx_hex)
        print(f"✅ 交易已发送！TXID: {result}")
    except Exception as e:
        print(f"Service 发送失败: {e}")
        print(f"尝试直接发送到 mempool.space...")
        
        try:
            # 直接发送到 mempool.space（使用正确的 API 端点）
            response = requests.post(
                'https://mempool.space/signet/api/tx',
                data=raw_tx_hex,
                headers={'Content-Type': 'text/plain'},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.text.strip()
                print(f"✅ 交易已发送到 mempool.space！TXID: {result}")
            else:
                print(f"❌ 发送失败: {response.status_code}")
                print(f"响应: {response.text}")
                print(f"\n原始交易 hex (完整):")
                print(raw_tx_hex)
                print(f"\n你可以手动发送到: https://mempool.space/signet/tx/push")
        except Exception as e2:
            print(f"❌ 所有发送方式都失败了: {e2}")
            print(f"\n原始交易 hex (完整):")
            print(raw_tx_hex)
            print(f"\n你可以手动发送到: https://mempool.space/signet/tx/push")