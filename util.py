from bitcoinlib.services.services import Service
import json

def parse_op_return(script_hex):
    """
    解析 OP_RETURN 脚本中的数据
    
    Args:
        script_hex: 十六进制格式的脚本字符串
    
    Returns:
        dict: 包含解析结果的字典
    """
    if not script_hex or len(script_hex) < 4:
        return None
    
    # OP_RETURN 操作码是 0x6a
    if script_hex[:2] != '6a':
        return None
    
    # 获取数据长度（第二个字节）
    data_length_hex = script_hex[2:4]
    data_length = int(data_length_hex, 16)
    
    # 提取数据部分（从第4个字符开始，长度为 data_length * 2，因为每个字节用2个十六进制字符表示）
    data_hex = script_hex[4:4 + data_length * 2]
    
    # 将十六进制转换为字节
    data_bytes = bytes.fromhex(data_hex)
    
    return data_bytes.decode('utf-8', errors='ignore')


if __name__ == "__main__":
    op_return = parse_op_return('6a22616c742e7369676e65746661756365742e636f6d207c2020313735207c20768c2a48')
    print(op_return)
