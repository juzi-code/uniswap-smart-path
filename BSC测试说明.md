# BSC (币安智能链) Smart Path 测试指南

## 概述
这个指南将帮助您测试 `get_swap_in_path` 函数在 BSC (币安智能链) 网络上的功能，使用 PancakeSwap 作为 DEX 协议。

## 什么是 BSC 和 PancakeSwap？
- **BSC (币安智能链)**: 币安开发的以太坊兼容区块链，交易费用更低，速度更快
- **PancakeSwap**: BSC 上最大的去中心化交易所，类似于以太坊上的 Uniswap
- **WBNB**: BSC 上的原生代币，类似于以太坊上的 WETH

## 快速开始

### 1. 安装依赖
```bash
pip install -r simple_requirements.txt
```

### 2. 获取 BSC RPC 端点
您需要一个 BSC RPC 端点来连接区块链网络。推荐使用：
- **BSC 官方端点**: https://bsc-dataseed1.binance.org/ (免费)
- **Ankr**: https://rpc.ankr.com/bsc (免费)
- **Moralis**: https://speedy-nodes-nyc.moralis.io/YOUR_API_KEY/bsc/mainnet (需要注册)

### 3. 运行 BSC 测试
```bash
python simple_test_bsc.py
```

## 测试内容
脚本会测试以下 BSC 代币交换对：
1. **WBNB → USDC**: 1 WBNB 能换多少 USDC
2. **USDC → DAI**: 1000 USDC 能换多少 DAI  
3. **CAKE → WBNB**: 100 CAKE 能换多少 WBNB
4. **BUSD → USDT**: 1000 BUSD 能换多少 USDT

## BSC 代币信息

### 主要代币地址
- **WBNB**: `0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c` (18位小数)
- **USDC**: `0x8ac76a51cc950d9822d68b83fe1ad97b32cd580d` (18位小数)
- **USDT**: `0x55d398326f99059fF775485246999027B3197955` (18位小数)
- **DAI**: `0x1AF3F329e8BE154074D8769D1FFa4eE058B1DBc3` (18位小数)
- **CAKE**: `0x0E09FaBB73Bd3Ade0a17ECC321fD13a19e81cE82` (18位小数)
- **BUSD**: `0xe9e7CEA3DedcA5984780Bafc599bD69ADd087D56` (18位小数)

### PancakeSwap 合约地址
- **V2 Router**: `0x10ED43C718714eb63d5aA57B78B54704E256024E`
- **V2 Factory**: `0xcA143Ce32Fe78f1f7019d7d551a6402fC5350c73`
- **V3 Quoter**: `0xB048Bbc1Ee6b733FFfCFb9e9CeF7375518e25997`
- **V3 Factory**: `0x0BFbCF9fa4f9C56B0F40a671Ad40E0805A091865`

## 输出示例
```
🚀 开始测试 BSC Smart Path...
==================================================
📡 连接到 BSC 网络...
✅ 已连接到 BSC 链 ID: 56
🔧 创建 PancakeSwap SmartPath 实例...
✅ PancakeSwap SmartPath 实例创建成功

📊 测试用例 1: WBNB -> USDC
------------------------------
🔄 正在查找 WBNB -> USDC 的最佳路径...
   输入数量: 1.000000 WBNB (小数位数: 18)
✅ 找到 1 个路径:
   路径 1:
     - 权重: 100%
     - 函数: V3_SWAP_EXACT_IN
     - 预估输出: 250.000000 USDC (小数位数: 18)
     - 路径: WBNB (0.05%) -> USDC
     - 原始路径: ('0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c', 500, '0x8ac76a51cc950d9822d68b83fe1ad97b32cd580d')
📈 总预估输出: 250.000000 USDC
```

## 与以太坊版本的区别

### 1. 网络配置
- **链 ID**: 56 (BSC) vs 1 (以太坊)
- **DEX 协议**: PancakeSwap vs Uniswap
- **原生代币**: WBNB vs WETH

### 2. 代币小数位数
- **BSC**: 大多数代币使用 18 位小数
- **以太坊**: 稳定币通常使用 6 位小数

### 3. 费用结构
- **BSC**: 交易费用更低 (约 $0.01-0.1)
- **以太坊**: 交易费用较高 (可能 $5-50+)

## 常见问题

### Q: 为什么选择 BSC？
A: BSC 提供更低的交易费用和更快的确认时间，适合测试和开发。

### Q: PancakeSwap 和 Uniswap 有什么区别？
A: 两者功能相似，但运行在不同的区块链上。PancakeSwap 是 BSC 上的 Uniswap 分叉。

### Q: 如何获取 BSC 代币进行测试？
A: 您可以通过以下方式获取 BSC 代币：
1. 从币安交易所直接提取到 BSC 网络
2. 使用 BSC 桥接从以太坊转移代币
3. 在 PancakeSwap 上交换 BNB 获取其他代币

### Q: 测试结果准确吗？
A: 结果是基于当前 BSC 区块链状态的实时估算，实际交易时可能会有小幅差异。

## 下一步
如果您想深入了解：
1. 查看 `integration_tests/main_bsc.py` 中的完整测试示例
2. 阅读 `README.md` 了解更高级的用法
3. 查看 PancakeSwap 官方文档了解 BSC 生态

## 技术支持
如果遇到问题，可以：
1. 查看项目的 GitHub Issues
2. 阅读 PancakeSwap 官方文档
3. 寻求 BSC 社区帮助
