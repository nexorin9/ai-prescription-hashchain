# AI处方操作日志哈希链审计平台

基于 HMAC-SHA256 链式哈希的防篡改审计工具，服务医院信息科/医务部/医保办的 AI 处方责任追溯场景。

## 核心功能

- **哈希链引擎**：使用 HMAC-SHA256 对 AI 处方操作日志进行链式哈希，确保时间序不可篡改
- **预共识签名**：多方（医生/药师/医保）对"正常处方标准"预先签名，AI 生成建议后自动比对偏差
- **完整性验证**：检测哈希链断点，识别可疑篡改位置
- **报告导出**：支持 JSON 和 HTML 格式审计报告，可直接用于飞检举证

## 目标岗位

| 岗位 | 用途 |
|------|------|
| 信息科 | 配置 AI 处方审计规则、集成 HIS 日志接口 |
| 医务部 | 调取审计报告用于飞检/等级评审举证 |
| 医保办 | 核查 AI 处方责任链合规性 |
| 医生 | 操作习惯不变（AI 在后台记录） |

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 构建哈希链

```bash
python -m src.cli ingest --input data/sample_log.jsonl --output chain.json
```

### 验证链完整性

```bash
python -m src.cli verify --chain chain.json
```

### 生成审计报告

```bash
python -m src.cli report --chain chain.json --output report.html
```

## 技术架构

```
src/
├── models.py       # 数据模型与验证
├── hashchain.py    # 哈希链核心引擎
├── consensus.py    # 预共识签名模块
├── verify.py       # 验证引擎
├── report.py       # 报告生成器
├── cli.py          # 命令行工具
└── api.py          # REST API
```

## 最小数据契约

**输入**：AI 处方操作日志 JSONL
```json
{"user_id": "...", "action": "ai_suggest|auto_renew|manual_confirm",
 "timestamp": "...", "prescription_id": "...", "doctor_id": "...",
 "ai_confidence": 0.95, "content_hash": "..."}
```

**输出**：
- 哈希链完整性报告（JSON + HTML）
- 可疑断点清单（JSON）
- 预共识签名验证结果（JSON）

## 合规依据

满足《互联网诊疗监管细则》可追溯要求，为 AI 处方操作提供不可篡改的审计证据链。

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！
Wechat:gdgdmp
![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |