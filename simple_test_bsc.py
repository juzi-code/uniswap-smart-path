#!/usr/bin/env python3
"""
简单的 BSC (币安智能链) Smart Path 测试脚本
这个脚本可以帮助您测试 get_swap_in_path 函数在 BSC 网络上的基本功能

使用方法:
1. 确保您有有效的 BSC RPC 端点
2. 运行: python simple_test_bsc.py
"""

import asyncio
import os
import time
from web3 import AsyncWeb3
from uniswap_smart_path import SmartPath

# 配置您的 BSC RPC 端点
# 请替换为您自己的 BSC RPC 端点 URL
BSC_RPC_ENDPOINT = "https://bitter-responsive-silence.bsc.quiknode.pro/fbf2f0b800682ab874076aaad99d3e82b57db9a3/"  # 免费的 BSC 公共端点

# BSC 网络上的常用代币地址
BSC_TOKENS = {
    "WBNB": "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",  # Wrapped BNB
    "USDC": "0x8AC76a51cc950d9822D68b83fE1Ad97B32Cd580d",  # USD Coin
    "USDT": "0x55d398326f99059fF775485246999027B3197955",  # Tether USD
    "DAI": "0x1AF3F329e8BE154074D8769D1FFa4eE058B1DBc3",   # Dai Stablecoin
    "UNI": "0xBf5140A22578168FD562DCcF235E5D43A02ce9B1",   # Uniswap
    "CAKE": "0x0E09FaBB73Bd3Ade0a17ECC321fD13a19e81cE82",  # PancakeSwap Token
    "BUSD": "0xe9e7CEA3DedcA5984780Bafc599bD69ADd087D56",   # Binance USD
    "MANA": "0xBEfDdC00ad4bc1bcD08499D3D0fc545278B71461",  # PancakeSwap Token
    "CZPN": "0x6111B14a18E49966aB621084756E00578C58Df0F"  # PancakeSwap Token
}

# 代币小数位数缓存
TOKEN_DECIMALS = {}

# PancakeSwap 配置
PANCAKESWAP_V2_ROUTER = "0x10ED43C718714eb63d5aA57B78B54704E256024E"
PANCAKESWAP_V2_FACTORY = "0xcA143Ce32Fe78f1f7019d7d551a6402fC5350c73"
PANCAKESWAP_V3_QUOTER = "0xB048Bbc1Ee6b733FFfCFb9e9CeF7375518e25997"
PANCAKESWAP_V3_FACTORY = "0x0BFbCF9fa4f9C56B0F40a671Ad40E0805A091865"

# BSC 网络的配置
BSC_PIVOT_TOKENS = (
    BSC_TOKENS["WBNB"],
    BSC_TOKENS["USDT"], 
    BSC_TOKENS["USDC"],
    BSC_TOKENS["DAI"]
)
BSC_V3_POOL_FEES = (100, 500, 2500, 10000)  # 0.01%, 0.05%, 0.25%, 1%

async def test_bsc_swap_path():
    """测试 BSC 网络上的 get_swap_in_path 函数"""
    print("🚀 开始测试 BSC Smart Path...")
    print("=" * 50)
    
    try:
        # 创建 Web3 连接
        print("📡 连接到 BSC 网络...")
        w3 = AsyncWeb3(AsyncWeb3.AsyncHTTPProvider(BSC_RPC_ENDPOINT))
        
        # 检查连接
        chain_id = await w3.eth.chain_id
        print(f"✅ 已连接到 BSC 链 ID: {chain_id}")
        
        if chain_id != 56:
            print("⚠️  警告: 当前连接的链 ID 不是 BSC 主网 (56)")
        
        # 创建自定义 SmartPath 实例 (PancakeSwap)
        print("🔧 创建 PancakeSwap SmartPath 实例...")
        smart_path = await SmartPath.create_custom(
            w3,
            pivot_tokens=BSC_PIVOT_TOKENS,
            v3_pool_fees=BSC_V3_POOL_FEES,
            v2_router=PANCAKESWAP_V2_ROUTER,
            v2_factory=PANCAKESWAP_V2_FACTORY,
            v3_quoter=PANCAKESWAP_V3_QUOTER,
            v3_factory=PANCAKESWAP_V3_FACTORY,
        )
        print("✅ PancakeSwap SmartPath 实例创建成功")
        
        # 测试用例 1: WBNB -> USDC
        print("\n📊 测试用例 1: WBNB -> USDC")
        print("-" * 30)
        await test_single_swap(
            smart_path, 
            BSC_TOKENS["WBNB"], 
            BSC_TOKENS["USDC"], 
            1 * 10**18,  # 1 WBNB
            "WBNB", 
            "USDC"
        )
        
        # 测试用例 2: USDC -> DAI
        print("\n📊 测试用例 2: USDC -> DAI")
        print("-" * 30)
        await test_single_swap(
            smart_path, 
            BSC_TOKENS["USDC"], 
            BSC_TOKENS["DAI"], 
            1000 * 10**18,  # 1000 USDC (BSC上USDC是18位小数)
            "USDC", 
            "DAI"
        )
        
        # 测试用例 3: CAKE -> WBNB
        print("\n📊 测试用例 3: CAKE -> WBNB")
        print("-" * 30)
        await test_single_swap(
            smart_path, 
            BSC_TOKENS["CAKE"], 
            BSC_TOKENS["WBNB"], 
            100 * 10**18,  # 100 CAKE
            "CAKE", 
            "WBNB"
        )
        
        # 测试用例 4: MANA -> CZPN
        print("\n📊 测试用例 4: MANA -> CZPN")
        print("-" * 30)
        await test_single_swap(
            smart_path, 
            BSC_TOKENS["MANA"], 
            BSC_TOKENS["CZPN"], 
            100 * 10**18,  # 100 MANA
            "MANA", 
            "CZPN"
        )
        
        print("\n🎉 所有 BSC 测试完成！")
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {e}")
        print("\n💡 请检查:")
        print("   1. BSC RPC 端点是否正确")
        print("   2. 网络连接是否正常")
        print("   3. 是否连接到 BSC 主网")

def get_token_symbol(address):
    """根据合约地址获取代币符号"""
    for symbol, addr in BSC_TOKENS.items():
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
    print("📖 BSC 测试使用说明:")
    print("=" * 50)
    print("1. 这个脚本测试 BSC (币安智能链) 网络上的代币交换")
    print("2. 使用 PancakeSwap 作为 DEX 协议")
    print("3. 支持 PancakeSwap V2 和 V3 池")
    print()
    print("4. 脚本将测试以下代币交换对:")
    print("   - WBNB -> USDC")
    print("   - USDC -> DAI") 
    print("   - CAKE -> WBNB")
    print("   - MANA -> CZPN")
    print()
    print("5. 运行脚本:")
    print("   python simple_test_bsc.py")
    print()

if __name__ == "__main__":
    print_usage_instructions()
    
    # 运行测试
    asyncio.run(test_bsc_swap_path())
