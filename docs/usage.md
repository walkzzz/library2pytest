# 自动化测试框架使用指南

## 1. 框架核心概念

### 1.1 框架架构

自动化测试框架采用分层架构设计，主要包含以下核心模块：

```
┌─────────────────────────────────────────────────────────────┐
│                      测试执行层 (pytest)                     │
├─────────────────────────────────────────────────────────────┤
│                   测试用例读取层 (TestCaseReader)             │
├─────────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌────────────┐  │
│  │ 配置管理 │  │ 日志管理 │  │ 数据库操作│  │ 自动化库   │  │
│  └──────────┘  └──────────┘  └──────────┘  └────────────┘  │
├─────────────────────────────────────────────────────────────┤
│                    外部依赖层 (各种驱动)                      │
└─────────────────────────────────────────────────────────────┘
```

### 1.2 核心模块说明

- **配置管理**：负责加载和管理测试配置
- **日志管理**：记录测试执行过程和结果
- **数据库操作**：提供数据库连接和操作功能
- **自动化库**：封装Web、桌面、移动自动化操作
- **测试用例读取**：支持多种格式的测试用例读取

## 2. 测试用例编写规范

### 2.1 测试用例格式支持

框架支持以下格式的测试用例：

| 格式 | 扩展名 | 特点 | 适用场景 |
|------|--------|------|----------|
| YAML | `.yaml`, `.yml` | 结构化、易读、支持注释 | 推荐使用，适用于大部分场景 |
| JSON | `.json` | 结构化、易于机器处理 | 适用于需要程序生成的测试用例 |
| Excel | `.xlsx` | 可视化编辑、易于维护 | 适用于非技术人员编写测试用例 |
| Markdown | `.md` | 易于阅读和共享、支持表格 | 适用于文档和测试用例结合的场景 |

### 2.2 YAML格式测试用例

#### 单测试用例格式

```yaml
# 单测试用例格式
test_case_id: TC_API_001
test_objective: 测试API接口的基本功能
preconditions: 服务已启动，数据库已初始化
test_steps: 
  - 步骤1：发送GET请求到/api/v1/users
  - 步骤2：验证响应状态码为200
  - 步骤3：验证返回数据格式正确
expected_results: 
  - 响应状态码为200
  - 返回包含至少1个用户信息
  - 每个用户包含id、name、email字段
test_data: 
  url: https://api.example.com/v1/users
  method: GET
priority: high
test_type: api
```

#### 多测试用例格式

```yaml
# 多测试用例格式，使用---分隔多个文档
---
test_case_id: TC_API_001
test_objective: 测试API接口的基本功能
# ... 其他字段
---
test_case_id: TC_API_002
test_objective: 测试API接口的错误处理
# ... 其他字段
```

### 2.3 JSON格式测试用例

```json
{
  "TC_API_001": [
    {
      "用例ID": "TC_API_001",
      "测试模块": "API测试",
      "测试标题": "测试API接口的基本功能",
      "前置条件": "服务已启动，数据库已初始化",
      "操作步骤": "1. 发送GET请求到/api/v1/users\n2. 验证响应状态码为200\n3. 验证返回数据格式正确",
      "预期结果": "1. 响应状态码为200\n2. 返回包含至少1个用户信息\n3. 每个用户包含id、name、email字段",
      "优先级": "high",
      "测试类型": "api"
    }
  ]
}
```

### 2.4 Excel格式测试用例

Excel测试用例需要包含以下列：

| 列名 | 说明 | 必需 |
|------|------|------|
| 用例ID | 测试用例唯一标识 | 是 |
| 测试模块 | 测试用例所属模块 | 是 |
| 测试标题 | 测试用例标题 | 是 |
| 前置条件 | 测试执行前的准备工作 | 否 |
| 操作步骤 | 测试执行步骤 | 是 |
| 预期结果 | 预期的测试结果 | 是 |
| 优先级 | 测试用例优先级（high/medium/low） | 否 |
| 测试类型 | 测试类型（api/web/desktop/mobile） | 否 |
| 实际结果 | 测试实际执行结果 | 否（执行后填写） |

### 2.5 Markdown格式测试用例

```markdown
# API测试用例

## 测试用例表格

| 用例ID | 测试模块 | 测试标题 | 前置条件 | 操作步骤 | 预期结果 | 优先级 | 测试类型 |
|--------|----------|----------|----------|----------|----------|--------|----------|
| TC_API_001 | API测试 | 测试API接口的基本功能 | 服务已启动 | 1. 发送GET请求<br>2. 验证状态码 | 状态码为200 | high | api |
```

## 3. 测试执行命令

### 3.1 基本执行命令

```bash
# 运行所有测试用例
pytest

# 运行指定目录的测试用例
pytest test_cases/

# 运行指定文件的测试用例
pytest test_cases/test_example.py

# 运行指定类的测试用例
pytest test_cases/test_example.py::TestFramework

# 运行指定方法的测试用例
pytest test_cases/test_example.py::TestFramework::test_config_loading
```

### 3.2 执行参数说明

| 参数 | 说明 | 示例 |
|------|------|------|
| `-v`, `--verbose` | 详细输出模式 | `pytest -v` |
| `-s`, `--capture=no` | 显示标准输出 | `pytest -s` |
| `-k` | 按关键字匹配测试用例 | `pytest -k "config"` |
| `-m` | 按标记运行测试用例 | `pytest -m "smoke"` |
| `-x` | 遇到失败立即停止 | `pytest -x` |
| `--tb=short` | 简短的错误信息 | `pytest --tb=short` |
| `--html=report.html` | 生成HTML报告 | `pytest --html=report.html` |
| `--alluredir=reports/allure` | 生成Allure报告 | `pytest --alluredir=reports/allure` |

### 3.3 按标记运行测试

框架支持以下内置标记：

- `smoke`：冒烟测试用例
- `regression`：回归测试用例
- `api`：API测试用例
- `web`：Web自动化测试用例
- `desktop`：桌面自动化测试用例
- `mobile`：移动自动化测试用例

```bash
# 运行冒烟测试
pytest -m smoke

# 运行API回归测试
pytest -m "api and regression"

# 运行Web和Mobile测试
pytest -m "web or mobile"
```

### 3.4 并行执行测试

```bash
# 使用4个进程并行执行
pytest -n 4

# 自动检测CPU核心数执行
pytest -n auto
```

## 4. 报告生成和查看

### 4.1 HTML报告

```bash
# 安装pytest-html插件
pip install pytest-html

# 生成HTML报告
pytest --html=reports/html/report.html

# 生成独立的HTML报告（包含CSS）
pytest --html=reports/html/report.html --self-contained-html
```

### 4.2 Allure报告

#### 安装Allure

- Windows：下载Allure压缩包，解压后将bin目录添加到系统PATH
- Linux：`sudo apt-get install allure` 或下载压缩包安装
- macOS：`brew install allure`

#### 生成和查看Allure报告

```bash
# 安装allure-pytest插件
pip install allure-pytest

# 生成Allure报告数据
pytest --alluredir=reports/allure

# 查看Allure报告（启动本地服务器）
allure serve reports/allure

# 生成静态Allure报告
allure generate reports/allure -o reports/allure-static
```

### 4.3 日志报告

日志文件默认保存在`logs/`目录下：

- `logs/pytest.log`：pytest框架日志
- `logs/test.log`：业务逻辑日志

## 5. 配置管理

### 5.1 配置文件结构

配置文件使用YAML格式，默认路径为`config/config.yaml`：

```yaml
# 环境配置
test:
  base_url: "https://test-api.example.com"
  timeout: 30
dev:
  base_url: "https://dev-api.example.com"
  timeout: 15
production:
  base_url: "https://api.example.com"
  timeout: 10

# 数据库配置
database:
  host: "localhost"
  port: 3306
  user: "test"
  password: "test123"
  dbname: "test_db"
  type: "sqlite"

# 日志配置
logging:
  level: "INFO"
  file: "logs/test.log"
```

### 5.2 配置文件使用

```python
from utils.read_yaml import read_yaml_file, get_config
from config.setting import CONFIG_FILE, ENV

# 读取完整配置
config = read_yaml_file(CONFIG_FILE)

# 读取当前环境配置
env_config = get_config(CONFIG_FILE, ENV)

# 访问配置项
base_url = env_config['base_url']
timeout = env_config['timeout']
```

## 6. 日志管理

### 6.1 日志级别

支持以下日志级别（从低到高）：

- `DEBUG`：详细调试信息
- `INFO`：正常运行信息
- `WARNING`：警告信息
- `ERROR`：错误信息
- `CRITICAL`：严重错误信息

### 6.2 日志使用

```python
from utils.logger import logger, get_logger

# 使用默认日志记录器
logger.debug("这是一条DEBUG日志")
logger.info("这是一条INFO日志")
logger.warning("这是一条WARNING日志")
logger.error("这是一条ERROR日志")
logger.critical("这是一条CRITICAL日志")

# 创建自定义日志记录器
custom_logger = get_logger("custom_logger")
custom_logger.info("这是自定义日志")
```

## 7. 数据库操作

### 7.1 数据库配置

在`config/config.yaml`中配置数据库连接信息：

```yaml
database:
  type: "sqlite"  # 支持sqlite, mysql, postgresql
  host: "localhost"
  port: 3306
  user: "test"
  password: "test123"
  dbname: "test.db"
```

### 7.2 数据库操作示例

```python
from utils.db import db

# 连接数据库
with db:
    # 创建表
    db.create_table("users", {
        "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
        "name": "TEXT NOT NULL",
        "email": "TEXT UNIQUE"
    })
    
    # 插入数据
    user_id = db.insert("users", {"name": "张三", "email": "zhangsan@example.com"})
    
    # 查询数据
    user = db.fetch_one("SELECT * FROM users WHERE id = ?", (user_id,))
    print(f"查询结果: {user}")
    
    # 更新数据
    db.update("users", {"name": "李四"}, {"id": user_id})
    
    # 删除数据
    db.delete("users", {"id": user_id})
```

## 8. 自动化库使用

### 8.1 Web自动化

```python
from utils.automation import AutomationLib

# 使用Selenium
with AutomationLib(lib_type="web", driver_type="selenium", browser="chrome") as web_lib:
    web_lib.get("https://www.example.com")
    web_lib.click("#login-btn")
    web_lib.send_keys("#username", "admin")
    web_lib.send_keys("#password", "password")
    web_lib.click("#submit-btn")
    web_lib.screenshot("login_result.png")

# 使用Playwright
with AutomationLib(lib_type="web", driver_type="playwright", browser="chromium") as web_lib:
    web_lib.get("https://www.example.com")
    web_lib.click("#element-id")
```

### 8.2 桌面自动化

```python
from utils.automation import AutomationLib

with AutomationLib(lib_type="desktop", driver_type="pywinauto") as desktop_lib:
    # 启动应用程序
    desktop_lib.start_app("notepad.exe")
    
    # 查找窗口
    window = desktop_lib.find_window("无标题 - 记事本")
    
    # 操作控件
    window.send_keys("Hello, World!")
    
    # 关闭应用
    desktop_lib.close()
```

## 9. 测试用例读取

### 9.1 测试用例读取示例

```python
from utils.testcase_reader import testcase_reader

# 读取YAML格式测试用例
yaml_testcases = testcase_reader.read_testcases("data/test_cases.yaml")

# 读取JSON格式测试用例
json_testcases = testcase_reader.read_testcases("data/test_cases.json")

# 读取Excel格式测试用例
excel_testcases = testcase_reader.read_testcases("data/test_cases.xlsx")

# 读取Markdown格式测试用例
md_testcases = testcase_reader.read_testcases("data/test_cases.md")

# 写入测试结果
testcase_reader.write_testcase_result("data/test_cases.json", "TC_001", "通过")
```

## 10. 自定义测试脚本编写

### 10.1 基本测试脚本结构

```python
import pytest
import allure
from utils.logger import logger
from utils.testcase_reader import testcase_reader

@allure.feature("测试功能模块")
class TestModule:
    
    @allure.story("测试用例分组")
    def test_case(self):
        """
        测试用例描述
        """
        logger.info("开始执行测试用例")
        
        # 测试逻辑
        testcases = testcase_reader.read_testcases("data/test_cases.yaml")
        assert len(testcases) > 0, "测试用例列表不能为空"
        
        logger.info("测试用例执行完成")
```

### 10.2 使用fixture

```python
import pytest
from utils.db import db

@pytest.fixture(scope="module")
def setup_db():
    """数据库初始化fixture"""
    with db:
        # 初始化数据库
        db.create_table("test_table", {
            "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
            "name": "TEXT"
        })
    
    yield db
    
    # 清理数据
    with db:
        db.execute("DROP TABLE IF EXISTS test_table")

@allure.feature("数据库测试")
def test_database_operation(setup_db):
    """测试数据库操作"""
    with setup_db:
        setup_db.insert("test_table", {"name": "测试数据"})
        result = setup_db.fetch_one("SELECT * FROM test_table")
        assert result is not None
```

## 11. 常见使用场景

### 11.1 API测试

```python
import pytest
import allure
import requests
from utils.logger import logger
from config.setting import BASE_URL

@allure.feature("API测试")
class TestAPI:
    
    @allure.story("GET请求测试")
    def test_get_users(self):
        """测试获取用户列表"""
        logger.info(f"发送GET请求到: {BASE_URL}/api/v1/users")
        response = requests.get(f"{BASE_URL}/api/v1/users")
        
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        assert isinstance(response.json(), list), "预期返回列表格式"
        
        logger.info(f"GET请求成功，返回{len(response.json())}条数据")
    
    @allure.story("POST请求测试")
    def test_create_user(self):
        """测试创建用户"""
        user_data = {"name": "测试用户", "email": "test@example.com"}
        logger.info(f"发送POST请求到: {BASE_URL}/api/v1/users，数据: {user_data}")
        
        response = requests.post(f"{BASE_URL}/api/v1/users", json=user_data)
        
        assert response.status_code == 201, f"预期状态码201，实际得到{response.status_code}"
        
        created_user = response.json()
        assert created_user["name"] == user_data["name"], "创建的用户名不匹配"
        assert created_user["email"] == user_data["email"], "创建的邮箱不匹配"
        
        logger.info(f"POST请求成功，创建用户ID: {created_user['id']}")
```

### 11.2 数据驱动测试

```python
import pytest
import allure
from utils.testcase_reader import testcase_reader

@allure.feature("数据驱动测试")
class TestDataDriven:
    
    @allure.story("多组数据测试")
    @pytest.mark.parametrize("a, b, expected", [
        (1, 2, 3),
        (2, 3, 5),
        (3, 4, 7)
    ])
    def test_addition(self, a, b, expected):
        """测试加法运算"""
        assert a + b == expected, f"{a} + {b} 应该等于 {expected}"
    
    @allure.story("从文件读取数据测试")
    def test_from_yaml_file(self):
        """从YAML文件读取测试数据"""
        testcases = testcase_reader.read_testcases("data/test_cases.yaml")
        
        for testcase in testcases:
            with allure.step(f"执行测试用例: {testcase['id']} - {testcase['title']}"):
                # 测试逻辑
                assert testcase['id'] is not None, "测试用例ID不能为空"
                assert testcase['title'] is not None, "测试用例标题不能为空"
```

## 12. 高级功能

### 12.1 测试用例执行顺序

```bash
# 安装pytest-ordering插件
pip install pytest-ordering

# 在测试用例中使用
@pytest.mark.order(1)
def test_first():
    """第一个执行的测试用例"""
    pass

@pytest.mark.order(2)
def test_second():
    """第二个执行的测试用例"""
    pass
```

### 12.2 失败重跑

```bash
# 安装pytest-rerunfailures插件
pip install pytest-rerunfailures

# 重跑失败的测试用例（最多3次，每次间隔1秒）
pytest --reruns 3 --reruns-delay 1
```

### 12.3 跳过测试

```python
import pytest

@pytest.mark.skip(reason="功能暂未实现")
def test_skipped():
    """跳过的测试用例"""
    pass

@pytest.mark.skipif(condition, reason="满足条件时跳过")
def test_conditional_skip():
    """条件跳过的测试用例"""
    pass
```

## 13. 性能测试

### 13.1 测试执行时间

```bash
# 显示测试执行时间
pytest --durations=10

# 显示所有测试的执行时间
pytest --durations=0
```

### 13.2 内存使用监控

```bash
# 安装pytest-memory-profiler插件
pip install pytest-memory-profiler

# 监控内存使用
pytest --memray
```

---

**文档版本**：1.0
**创建日期**：2025-12-25
**更新日期**：2025-12-25