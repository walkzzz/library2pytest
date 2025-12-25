# Library2Pytest - 自动化测试框架

一个功能全面的自动化测试框架，支持API、Web、桌面和移动自动化测试，基于pytest框架开发。

## 功能特点

### 📋 多格式测试用例支持
- **YAML**：结构化、易读、支持注释，推荐使用
- **JSON**：结构化、易于机器处理
- **Excel**：可视化编辑、易于维护
- **Markdown**：易于阅读和共享、支持表格

### 🚀 多类型自动化支持
- **API测试**：支持HTTP/HTTPS请求，自动验证响应
- **Web自动化**：支持Selenium和Playwright，统一接口
- **桌面自动化**：支持PyWinAuto，适用于Windows应用
- **移动自动化**：支持Appium，适用于Android和iOS应用

### 📊 强大的报告系统
- **Allure报告**：美观、详细、支持交互式查看
- **HTML报告**：简单直观、易于分享
- **日志系统**：支持多级日志、文件和控制台输出

### 🛠️ 丰富的工具集
- **配置管理**：支持多环境配置、动态加载
- **数据库操作**：支持SQLite、MySQL、PostgreSQL
- **数据驱动**：支持从外部文件读取测试数据
- **参数化测试**：减少重复代码，提高测试效率

### 📱 跨平台支持
- **Windows**：完全支持
- **Linux**：支持Web和API测试
- **macOS**：支持Web和API测试

## 快速开始

### 安装

```bash
# 克隆代码仓库
git clone https://github.com/walkzzz/library2pytest.git
cd library2pytest

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 运行测试

```bash
# 运行所有测试用例
pytest

# 运行特定模块的测试用例
pytest test_cases/test_example.py

# 运行单个测试用例
pytest test_cases/test_example.py::TestFramework::test_config_loading

# 生成Allure报告
pytest --alluredir=reports/allure
allure serve reports/allure

# 生成HTML报告
pytest --html=reports/html/report.html --self-contained-html
```

## 目录结构

```
├── config/              # 配置文件目录
├── data/                # 测试数据目录
├── docs/                # 文档目录
├── logs/                # 日志目录
├── reports/             # 报告目录
├── samples/             # 示例代码目录
├── test_cases/          # 测试用例目录
├── utils/               # 工具类目录
├── conftest.py          # pytest配置文件
├── pytest.ini           # pytest配置
├── README.md            # 项目说明文档
├── requirements.txt     # 依赖列表
└── setup.py             # 安装配置
```

## 测试用例编写

### YAML格式示例

```yaml
test_case_id: TC_API_001
test_objective: 测试获取用户列表接口
test_type: api
priority: high
test_data:
  method: GET
  url: /api/v1/users
  expected_status: 200
expected_results:
  - 响应状态码为200
  - 返回数据为JSON数组
  - 每个用户包含id、name、email字段
```

### API测试示例

```python
import pytest
import allure
from utils.logger import logger
from config.setting import BASE_URL

@allure.feature("API测试")
class TestAPI:
    
    @allure.story("GET请求测试")
    def test_get_users(self):
        """测试获取用户列表"""
        logger.info(f"发送GET请求到: {BASE_URL}/api/v1/users")
        # 发送请求并验证响应
        # ...
```

## 配置管理

配置文件使用YAML格式，默认路径为`config/config.yaml`：

```yaml
# 环境配置
test:
  base_url: "https://test-api.example.com"
  timeout: 30
dev:
  base_url: "https://dev-api.example.com"
  timeout: 15

# 数据库配置
database:
  type: "sqlite"
  host: "localhost"
  dbname: "test.db"

# 日志配置
logging:
  level: "INFO"
  file: "logs/test.log"
```

## 文档

- **安装说明**：`docs/installation.md`
- **使用指南**：`docs/usage.md`
- **API文档**：`docs/api.md`
- **最佳实践**：`docs/best_practices.md`
- **示例代码**：`samples/`

## 示例代码

框架提供了丰富的示例代码，涵盖各种测试场景：

```bash
# 运行API测试示例
pytest samples/api/test_api_example.py -v

# 运行Web自动化测试示例
pytest samples/web/test_web_example.py -v

# 运行桌面自动化测试示例
pytest samples/desktop/test_desktop_example.py -v

# 运行移动自动化测试示例
pytest samples/mobile/test_mobile_example.py -v
```

## 技术栈

- **测试框架**：pytest
- **API测试**：requests
- **Web自动化**：Selenium、Playwright
- **桌面自动化**：PyWinAuto
- **移动自动化**：Appium
- **报告生成**：Allure、pytest-html
- **配置管理**：PyYAML
- **日志系统**：logging
- **数据库操作**：sqlite3、pymysql、psycopg2

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

## 联系方式

- **GitHub**：https://github.com/walkzzz/library2pytest
- **Email**：contact@example.com
- **文档**：https://walkzzz.github.io/library2pytest/

## 版本历史

- **v1.0.0**：初始版本，支持API、Web、桌面和移动自动化测试
