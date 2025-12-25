import os
from utils.read_yaml import read_yaml_file

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 配置文件路径
CONFIG_FILE = os.path.join(BASE_DIR, 'config', 'config.yaml')

# 加载配置
config = read_yaml_file(CONFIG_FILE)

# 当前环境（可通过环境变量设置）
ENV = os.getenv('ENV', 'test')

# 环境配置
ENV_CONFIG = config.get(ENV, config.get('test'))

# 基础URL
BASE_URL = ENV_CONFIG.get('base_url')

# 超时时间
TIMEOUT = ENV_CONFIG.get('timeout')

# 重试次数
RETRY_COUNT = ENV_CONFIG.get('retry_count')

# 数据库配置
DB_CONFIG = config.get('database')
DB_TYPE = DB_CONFIG.get('type')
DB_FILE = DB_CONFIG.get('file')

# 日志配置
LOG_CONFIG = config.get('logging')
LOG_LEVEL = LOG_CONFIG.get('level')
LOG_FORMAT = LOG_CONFIG.get('format')
LOG_FILE = LOG_CONFIG.get('file')

# 自动化库配置
AUTOMATION_CONFIG = config.get('automation')

# Web自动化配置
WEB_CONFIG = AUTOMATION_CONFIG.get('web')
SELENIUM_CONFIG = WEB_CONFIG.get('selenium')
PLAYWRIGHT_CONFIG = WEB_CONFIG.get('playwright')

# 桌面自动化配置
DESKTOP_CONFIG = AUTOMATION_CONFIG.get('desktop')
PYWINAUTO_CONFIG = DESKTOP_CONFIG.get('pywinauto')

# 移动自动化配置
MOBILE_CONFIG = AUTOMATION_CONFIG.get('mobile')
APPIUM_CONFIG = MOBILE_CONFIG.get('appium')

# 截图目录
SCREENSHOT_DIR = os.path.join(BASE_DIR, 'screenshots')

# 测试报告目录
REPORT_DIR = os.path.join(BASE_DIR, 'reports', 'allure')
