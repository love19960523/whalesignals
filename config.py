# config.py
"""
配置文件 - 設定交易對、週期、API 金鑰等
Northflank 部署版本 - 使用環境變數
"""

import os

# Binance API 配置 - 從環境變數讀取
BINANCE_API_KEY = os.getenv("BINANCE_API_KEY", "your_binance_api_key_here")
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET", "your_binance_api_secret_here")
BINANCE_BASE_URL = "https://fapi.binance.com"

# Telegram Bot 配置 - 從環境變數讀取
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "6421106655:AAG6luvu7JH-3xBrCTpqtFNhUA_xwNOD-oM")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "6241391718")

# 監控的交易對 - 從環境變數讀取或使用默認值
SYMBOLS_ENV = os.getenv("SYMBOLS", "BTCUSDT,ETHUSDT,BNBUSDT,SOLUSDT,XRPUSDT")
SYMBOLS = [symbol.strip() for symbol in SYMBOLS_ENV.split(",")]

# 時間週期配置（從小到大）
TIMEFRAMES = {
    "5m": {"interval": "5m", "weight": 1, "limit": 500},
    "15m": {"interval": "15m", "weight": 2, "limit": 500},
    "1h": {"interval": "1h", "weight": 3, "limit": 500},
    "4h": {"interval": "4h", "weight": 4, "limit": 500},
    "1d": {"interval": "1d", "weight": 5, "limit": 500}
}

# 短線週期（用於先行訊號）
SHORT_TERM_TIMEFRAMES = ["5m", "15m"]

# 長線週期（用於主要訊號）
LONG_TERM_TIMEFRAMES = ["1h", "4h", "1d"]

# 資料庫配置 - 使用持久化存儲
DATABASE_PATH = os.getenv("DATABASE_PATH", "/data/whale_signal.db")

# 更新間隔（秒） - 從環境變數讀取
UPDATE_INTERVAL = int(os.getenv("UPDATE_INTERVAL", "300"))

# WH/HC 計算參數
ZSCORE_WINDOW = 20

# 訊號判斷閾值
WH_THRESHOLD = 0.0
HC_THRESHOLD = 0.0

# 日誌配置
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "/logs/whale_signal.log")

# Northflank 特定配置
DEPLOY_ENV = os.getenv("DEPLOY_ENV", "production")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"