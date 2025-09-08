#!/usr/bin/env python3
"""
简单的 Uniswap Smart Path 测试脚本
这个脚本可以帮助您测试 get_swap_in_path 函数的基本功能

使用方法:
1. 确保您有有效的以太坊 RPC 端点 (如 Infura, Alchemy 等)
2. 运行: python simple_test.py
"""

import asyncio
import os
import time
from web3 import AsyncWeb3
from uniswap_smart_path import SmartPath

# 配置您的 RPC 端点
# 请替换为您自己的 RPC 端点 URL
RPC_ENDPOINT = "https://1rpc.io/eth"  # 请替换为您的实际 API 密钥

# 一些常用的代币地址 (以太坊主网)
TOKENS = {
    "WETH": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2",
    "USDC": "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48", 
    "USDT": "0xdAC17F958D2ee523a2206206994597C13D831ec7",
    "DAI": "0x6B175474E89094C44Da98b954EedeAC495271d0F",
    "UNI": "0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984"
}

# 代币小数位数缓存
TOKEN_DECIMALS = {}

async def test_swap_path():
    """测试 get_swap_in_path 函数"""
    print("🚀 开始测试 Uniswap Smart Path...")
    print("=" * 50)
    
    try:
        # 创建 Web3 连接
        print("📡 连接到以太坊网络...")
        w3 = AsyncWeb3(AsyncWeb3.AsyncHTTPProvider(RPC_ENDPOINT))
        
        # 检查连接
        chain_id = await w3.eth.chain_id
        print(f"✅ 已连接到链 ID: {chain_id}")
        
        # 创建 SmartPath 实例
        print("🔧 创建 SmartPath 实例...")
        smart_path = await SmartPath.create(w3)
        print("✅ SmartPath 实例创建成功")
        
        # 测试用例 1: WETH -> USDC
        print("\n📊 测试用例 1: WETH -> USDC")
        print("-" * 30)
        await test_single_swap(
            smart_path, 
            TOKENS["WETH"], 
            TOKENS["USDC"], 
            1 * 10**18,  # 1 WETH
            "WETH", 
            "USDC"
        )
        
        # 测试用例 2: USDC -> DAI
        print("\n📊 测试用例 2: USDC -> DAI")
        print("-" * 30)
        await test_single_swap(
            smart_path, 
            TOKENS["USDC"], 
            TOKENS["DAI"], 
            1000 * 10**6,  # 1000 USDC (6位小数)
            "USDC", 
            "DAI"
        )
        
        # 测试用例 3: UNI -> WETH
        print("\n📊 测试用例 3: UNI -> WETH")
        print("-" * 30)
        await test_single_swap(
            smart_path, 
            TOKENS["UNI"], 
            TOKENS["WETH"], 
            100 * 10**18,  # 100 UNI
            "UNI", 
            "WETH"
        )
        
        print("\n🎉 所有测试完成！")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {e}")
        print("\n💡 请检查:")
        print("   1. RPC 端点是否正确")
        print("   2. 网络连接是否正常")
        print("   3. API 密钥是否有效")

def get_token_symbol(address):
    """根据合约地址获取代币符号"""
    for symbol, addr in TOKENS.items():
        if addr.lower() == address.lower():
            return symbol
    return address[:6] + "..." + address[-4:]  # 如果找不到，显示地址的简化版本

async def get_token_decimals(w3, token_address):
    """获取代币的小数位数"""
    if token_address in TOKEN_DECIMALS:
        return TOKEN_DECIMALS[token_address]
    
    try:
        # ERC20 代币的 decimals() 函数 ABI
        decimals_abi = '[{"constant":true,"inputs":[],"name":"decimals","outputs":[{"name":"","type":"uint8"}],"payable":false,"stateMutability":"view","type":"function"}]'
        
        # 创建合约实例
        contract = w3.eth.contract(
            address=w3.to_checksum_address(token_address),
            abi=decimals_abi
        )
        
        # 调用 decimals() 函数
        decimals = await contract.functions.decimals().call()
        TOKEN_DECIMALS[token_address] = decimals
        return decimals
        
    except Exception as e:
        print(f"⚠️  无法获取代币 {token_address} 的小数位数: {e}")
        # 如果无法获取，使用默认值
        default_decimals = 18  # 大多数 ERC20 代币使用 18 位小数
        TOKEN_DECIMALS[token_address] = default_decimals
        return default_decimals

def format_path_info(path_info, function_type):
    """格式化路径信息，将地址替换为代币符号"""
    if function_type == "V2_SWAP_EXACT_IN":
        # V2 路径格式: (token0, token1)
        if len(path_info) == 2:
            token0_symbol = get_token_symbol(path_info[0])
            token1_symbol = get_token_symbol(path_info[1])
            return f"{token0_symbol} -> {token1_symbol}"
    elif function_type == "V3_SWAP_EXACT_IN":
        # V3 路径格式: (token0, fee, token1) 或 (token0, fee, token1, fee, token2)
        if len(path_info) >= 3:
            formatted_path = []
            for i in range(0, len(path_info), 2):
                if i < len(path_info):
                    token_symbol = get_token_symbol(path_info[i])
                    formatted_path.append(token_symbol)
                if i + 1 < len(path_info):
                    fee = path_info[i + 1]
                    formatted_path.append(f"({fee/10000}%)")
            return " -> ".join(formatted_path)
    
    # 如果无法识别格式，返回原始信息
    return str(path_info)

async def test_single_swap(smart_path, token_in_address, token_out_address, amount, token_in_name, token_out_name):
    """测试单个交换路径"""
    try:
        print(f"🔄 正在查找 {token_in_name} -> {token_out_name} 的最佳路径...")
        
        # 记录开始时间
        start_time = time.time()
        
        # 获取代币的小数位数
        decimals_start = time.time()
        token_in_decimals = await get_token_decimals(smart_path.w3, token_in_address)
        token_out_decimals = await get_token_decimals(smart_path.w3, token_out_address)
        decimals_time = time.time() - decimals_start
        
        # 计算输入数量的显示值
        input_display = amount / (10 ** token_in_decimals)
        print(f"   输入数量: {input_display:.6f} {token_in_name} (小数位数: {token_in_decimals})")
        print(f"   ⏱️  获取小数位数耗时: {decimals_time:.3f} 秒")
        
        # 调用 get_swap_in_path 函数
        path_start = time.time()
        paths = await smart_path.get_swap_in_path(amount, token_in_address, token_out_address)
        path_time = time.time() - path_start
        
        total_time = time.time() - start_time
        
        if not paths:
            print(f"❌ 未找到 {token_in_name} -> {token_out_name} 的交换路径")
            print(f"   ⏱️  总耗时: {total_time:.3f} 秒")
            return
            
        print(f"✅ 找到 {len(paths)} 个路径:")
        print(f"   ⏱️  路径计算耗时: {path_time:.3f} 秒")
        print(f"   ⏱️  总耗时: {total_time:.3f} 秒")
        
        total_estimate = 0
        for i, path in enumerate(paths, 1):
            estimate = path["estimate"]
            weight = path["weight"]
            function_type = path["function"]
            path_info = path["path"]
            
            total_estimate += estimate
            
            # 格式化路径信息
            formatted_path = format_path_info(path_info, function_type)
            
            # 计算输出数量的显示值
            output_display = estimate / (10 ** token_out_decimals)
            
            print(f"   路径 {i}:")
            print(f"     - 权重: {weight}%")
            print(f"     - 函数: {function_type}")
            print(f"     - 预估输出: {output_display:.6f} {token_out_name} (小数位数: {token_out_decimals})")
            print(f"     - 路径: {formatted_path}")
            print(f"     - 原始路径: {path_info}")
        
        # 计算总输出的显示值
        total_output_display = total_estimate / (10 ** token_out_decimals)
        print(f"📈 总预估输出: {total_output_display:.6f} {token_out_name}")
        
    except Exception as e:
        print(f"❌ 测试 {token_in_name} -> {token_out_name} 时出错: {e}")
        if 'start_time' in locals():
            total_time = time.time() - start_time
            print(f"   ⏱️  失败前耗时: {total_time:.3f} 秒")

def print_usage_instructions():
    """打印使用说明"""
    print("📖 使用说明:")
    print("=" * 50)
    print("1. 首先，您需要一个以太坊 RPC 端点")
    print("   推荐使用 Infura 或 Alchemy 等服务")
    print("   注册地址: https://infura.io/ 或 https://alchemy.com/")
    print()
    print("2. 编辑此脚本，将 RPC_ENDPOINT 替换为您的实际端点")
    print("   例如: https://eth-mainnet.g.alchemy.com/v2/YOUR_API_KEY")
    print()
    print("3. 运行脚本:")
    print("   python simple_test.py")
    print()
    print("4. 脚本将测试几个常见的代币交换对:")
    print("   - WETH -> USDC")
    print("   - USDC -> DAI") 
    print("   - UNI -> WETH")
    print()

if __name__ == "__main__":
    print_usage_instructions()
    
    # 检查是否设置了 RPC 端点
    if "YOUR_API_KEY" in RPC_ENDPOINT:
        print("⚠️  请先设置您的 RPC 端点!")
        print("   编辑 simple_test.py 文件，将 RPC_ENDPOINT 替换为您的实际端点")
        exit(1)
    
    # 运行测试
    asyncio.run(test_swap_path())
