# 自动化测试框架API文档

## 1. 配置管理模块 (read_yaml.py)

### 1.1 模块概述

配置管理模块负责加载和管理测试配置，支持从YAML文件中读取配置信息。

### 1.2 核心函数

#### `read_yaml_file(file_path)`

**功能**：读取YAML文件内容

**参数**：
- `file_path` (str)：YAML文件路径

**返回值**：
- `dict`：YAML文件内容，以字典形式返回

**异常**：
- `FileNotFoundError`：文件不存在时抛出
- `yaml.YAMLError`：YAML格式错误时抛出

**使用示例**：

```python
from utils.read_yaml import read_yaml_file

# 读取配置文件
config = read_yaml_file("config/config.yaml")
print(f"配置内容: {config}")
```

#### `get_config(config_file, env=None)`

**功能**：获取指定环境的配置信息

**参数**：
- `config_file` (str)：配置文件路径
- `env` (str, 可选)：环境名称，如"test"、"dev"、"production"

**返回值**：
- `dict`：指定环境的配置信息，如果未指定环境则返回完整配置

**异常**：
- `FileNotFoundError`：配置文件不存在时抛出

**使用示例**：

```python
from utils.read_yaml import get_config

# 获取当前环境配置
env_config = get_config("config/config.yaml", "test")
print(f"测试环境配置: {env_config}")

# 获取完整配置
full_config = get_config("config/config.yaml")
print(f"完整配置: {full_config}")
```

## 2. 日志管理模块 (logger.py)

### 2.1 模块概述

日志管理模块提供日志记录功能，支持多种日志级别和输出方式。

### 2.2 核心函数

#### `get_logger(name=None)`

**功能**：创建或获取日志记录器

**参数**：
- `name` (str, 可选)：日志记录器名称，默认为"root"

**返回值**：
- `logging.Logger`：日志记录器对象

**使用示例**：

```python
from utils.logger import get_logger

# 获取默认日志记录器
logger = get_logger()

# 获取自定义名称的日志记录器
custom_logger = get_logger("custom_logger")
```

#### 日志记录器方法

日志记录器支持以下方法（按日志级别从低到高）：

| 方法 | 功能 | 示例 |
|------|------|------|
| `logger.debug(msg, *args, **kwargs)` | 记录DEBUG级别的日志 | `logger.debug("这是一条DEBUG日志")` |
| `logger.info(msg, *args, **kwargs)` | 记录INFO级别的日志 | `logger.info("这是一条INFO日志")` |
| `logger.warning(msg, *args, **kwargs)` | 记录WARNING级别的日志 | `logger.warning("这是一条WARNING日志")` |
| `logger.error(msg, *args, **kwargs)` | 记录ERROR级别的日志 | `logger.error("这是一条ERROR日志")` |
| `logger.critical(msg, *args, **kwargs)` | 记录CRITICAL级别的日志 | `logger.critical("这是一条CRITICAL日志")` |

**使用示例**：

```python
from utils.logger import logger

# 记录不同级别的日志
logger.debug("调试信息")
logger.info("普通信息")
logger.warning("警告信息")
logger.error("错误信息")
logger.critical("严重错误信息")
```

## 3. 数据库操作模块 (db.py)

### 3.1 模块概述

数据库操作模块提供数据库连接和操作功能，支持多种数据库类型（SQLite、MySQL、PostgreSQL）。

### 3.2 核心类和方法

#### `Database` 类

**功能**：数据库操作类，提供数据库连接和操作方法

**属性**：
- `conn`：数据库连接对象
- `cursor`：数据库游标对象

**方法**：

##### `__init__(self, config=None)`

**功能**：初始化数据库连接

**参数**：
- `config` (dict, 可选)：数据库配置信息

##### `connect(self)`

**功能**：建立数据库连接

**返回值**：
- `bool`：连接成功返回True，失败返回False

##### `close(self)`

**功能**：关闭数据库连接

##### `execute(self, sql, params=None, auto_commit=True)`

**功能**：执行SQL语句

**参数**：
- `sql` (str)：SQL语句
- `params` (tuple/list/dict, 可选)：SQL参数
- `auto_commit` (bool, 可选)：是否自动提交，默认为True

**返回值**：
- `int`：受影响的行数

##### `fetch_one(self, sql, params=None)`

**功能**：执行查询并返回单行结果

**参数**：
- `sql` (str)：查询SQL语句
- `params` (tuple/list/dict, 可选)：SQL参数

**返回值**：
- `tuple`：查询结果，单行数据
- `None`：查询结果为空时返回

##### `fetch_all(self, sql, params=None)`

**功能**：执行查询并返回所有结果

**参数**：
- `sql` (str)：查询SQL语句
- `params` (tuple/list/dict, 可选)：SQL参数

**返回值**：
- `list`：查询结果列表，每个元素为一行数据

##### `create_table(self, table_name, columns)`

**功能**：创建数据表

**参数**：
- `table_name` (str)：表名
- `columns` (dict)：列定义，键为列名，值为列类型

**返回值**：
- `bool`：创建成功返回True，失败返回False

##### `insert(self, table_name, data)`

**功能**：插入数据

**参数**：
- `table_name` (str)：表名
- `data` (dict)：要插入的数据，键为列名，值为数据值

**返回值**：
- `int`：插入数据的ID

##### `update(self, table_name, data, condition)`

**功能**：更新数据

**参数**：
- `table_name` (str)：表名
- `data` (dict)：要更新的数据，键为列名，值为数据值
- `condition` (dict)：更新条件，键为列名，值为条件值

**返回值**：
- `int`：受影响的行数

##### `delete(self, table_name, condition)`

**功能**：删除数据

**参数**：
- `table_name` (str)：表名
- `condition` (dict)：删除条件，键为列名，值为条件值

**返回值**：
- `int`：受影响的行数

##### `__enter__(self)`

**功能**：支持上下文管理器，进入上下文时自动连接数据库

**返回值**：
- `Database`：数据库对象本身

##### `__exit__(self, exc_type, exc_val, exc_tb)`

**功能**：支持上下文管理器，退出上下文时自动关闭数据库连接

### 3.3 使用示例

```python
from utils.db import db

# 使用上下文管理器操作数据库
with db:
    # 创建表
    db.create_table("users", {
        "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
        "name": "TEXT NOT NULL",
        "age": "INTEGER",
        "email": "TEXT UNIQUE"
    })
    
    # 插入数据
    user_id = db.insert("users", {
        "name": "张三",
        "age": 25,
        "email": "zhangsan@example.com"
    })
    print(f"插入数据ID: {user_id}")
    
    # 查询数据
    user = db.fetch_one("SELECT * FROM users WHERE id = ?", (user_id,))
    print(f"查询结果: {user}")
    
    # 更新数据
    affected_rows = db.update("users", {"age": 26}, {"id": user_id})
    print(f"更新影响行数: {affected_rows}")
    
    # 删除数据
    affected_rows = db.delete("users", {"id": user_id})
    print(f"删除影响行数: {affected_rows}")
```

## 4. 测试用例读取模块 (testcase_reader.py)

### 4.1 模块概述

测试用例读取模块支持多种格式的测试用例读取，包括YAML、JSON、Excel和Markdown。

### 4.2 核心类和方法

#### `TestCaseReader` 类

**功能**：测试用例读取类，支持多种格式的测试用例读取

**方法**：

##### `read_testcases(file_path)`

**功能**：统一的测试用例读取接口

**参数**：
- `file_path` (str)：测试用例文件路径

**返回值**：
- `list`：测试用例列表，每个元素为一个测试用例字典

**异常**：
- `FileNotFoundError`：测试用例文件不存在时抛出
- `ValueError`：不支持的测试用例格式时抛出

**使用示例**：

```python
from utils.testcase_reader import testcase_reader

# 读取YAML格式测试用例
yaml_testcases = testcase_reader.read_testcases("data/test_cases.yaml")
print(f"YAML测试用例数量: {len(yaml_testcases)}")

# 读取JSON格式测试用例
json_testcases = testcase_reader.read_testcases("data/test_cases.json")
print(f"JSON测试用例数量: {len(json_testcases)}")
```

##### `write_testcase_result(file_path, testcase_id, actual_result)`

**功能**：写入测试用例实际结果

**参数**：
- `file_path` (str)：测试用例文件路径
- `testcase_id` (str)：测试用例ID
- `actual_result` (str)：实际结果

**返回值**：
- `None`

**使用示例**：

```python
from utils.testcase_reader import testcase_reader

# 写入测试结果
testcase_reader.write_testcase_result("data/test_cases.json", "TC_001", "通过")
```

### 4.3 测试用例格式支持

| 格式 | 扩展名 | 支持操作 |
|------|--------|----------|
| YAML | `.yaml`, `.yml` | 读取 |
| JSON | `.json` | 读取、写入结果 |
| Excel | `.xlsx` | 读取 |
| Markdown | `.md` | 读取 |

## 5. 自动化库模块 (automation/)

### 5.1 模块概述

自动化库模块封装了Web、桌面、移动自动化操作，提供统一的接口。

### 5.2 核心类和方法

#### `AutomationLib` 类

**功能**：自动化库统一入口类

**初始化参数**：
- `lib_type` (str)：自动化库类型，可选值："web"、"desktop"、"mobile"
- `driver_type` (str, 可选)：驱动类型，如"selenium"、"playwright"、"pywinauto"
- `**kwargs`：其他初始化参数，如浏览器类型、应用路径等

**方法**：

##### `__enter__()`

**功能**：支持上下文管理器，进入上下文时初始化自动化库

**返回值**：
- `AutomationLib`：自动化库对象本身

##### `__exit__(self, exc_type, exc_val, exc_tb)`

**功能**：支持上下文管理器，退出上下文时释放资源

##### `close()`

**功能**：关闭自动化库，释放资源

### 5.3 Web自动化库

#### 初始化参数

| 参数 | 说明 | 可选值 | 默认值 |
|------|------|--------|--------|
| `driver_type` | Web驱动类型 | "selenium", "playwright" | "selenium" |
| `browser` | 浏览器类型 | "chrome", "firefox", "edge" | "chrome" |
| `headless` | 是否无头模式 | True, False | False |
| `implicitly_wait` | 隐式等待时间（秒） | int | 10 |

#### 核心方法

| 方法 | 功能 | 参数 | 返回值 |
|------|------|------|--------|
| `get(url)` | 打开指定URL | `url` (str)：要打开的URL | `None` |
| `find_element(selector, by="css")` | 查找单个元素 | `selector` (str)：元素选择器<br>`by` (str)：定位方式 | WebElement对象 |
| `find_elements(selector, by="css")` | 查找多个元素 | `selector` (str)：元素选择器<br>`by` (str)：定位方式 | WebElement对象列表 |
| `click(selector, by="css")` | 点击元素 | `selector` (str)：元素选择器<br>`by` (str)：定位方式 | `None` |
| `send_keys(selector, keys, by="css")` | 输入文本 | `selector` (str)：元素选择器<br>`keys` (str)：要输入的文本<br>`by` (str)：定位方式 | `None` |
| `get_text(selector, by="css")` | 获取元素文本 | `selector` (str)：元素选择器<br>`by` (str)：定位方式 | str：元素文本 |
| `get_attribute(selector, attribute, by="css")` | 获取元素属性 | `selector` (str)：元素选择器<br>`attribute` (str)：属性名<br>`by` (str)：定位方式 | str：元素属性值 |
| `screenshot(file_path)` | 截图 | `file_path` (str)：截图保存路径 | `None` |
| `switch_to_frame(frame)` | 切换到iframe | `frame` (str/int)：iframe选择器或索引 | `None` |
| `switch_to_default_content()` | 切换到默认内容 | 无 | `None` |
| `execute_script(script, *args)` | 执行JavaScript | `script` (str)：JavaScript脚本<br>`*args`：脚本参数 | 脚本执行结果 |
| `back()` | 浏览器后退 | 无 | `None` |
| `forward()` | 浏览器前进 | 无 | `None` |
| `refresh()` | 刷新页面 | 无 | `None` |
| `close()` | 关闭浏览器 | 无 | `None` |

**使用示例**：

```python
from utils.automation import AutomationLib

# 使用Selenium Web自动化库
with AutomationLib(lib_type="web", driver_type="selenium", browser="chrome") as web_lib:
    # 打开URL
    web_lib.get("https://www.example.com")
    
    # 点击元素
    web_lib.click("#login-btn")
    
    # 输入文本
    web_lib.send_keys("#username", "admin")
    web_lib.send_keys("#password", "password")
    
    # 点击登录按钮
    web_lib.click("#submit-btn")
    
    # 截图
    web_lib.screenshot("login_result.png")
```

### 5.4 桌面自动化库

#### 初始化参数

| 参数 | 说明 | 可选值 | 默认值 |
|------|------|--------|--------|
| `driver_type` | 桌面驱动类型 | "pywinauto" | "pywinauto" |
| `app_path` | 应用程序路径 | str | None |

#### 核心方法

| 方法 | 功能 | 参数 | 返回值 |
|------|------|------|--------|
| `start_app(app_path)` | 启动应用程序 | `app_path` (str)：应用程序路径 | `None` |
| `find_window(title)` | 查找窗口 | `title` (str)：窗口标题 | 窗口对象 |
| `click(control)` | 点击控件 | `control` (str)：控件标识符 | `None` |
| `send_keys(keys, control=None)` | 输入文本 | `keys` (str)：要输入的文本<br>`control` (str, 可选)：控件标识符 | `None` |
| `get_text(control)` | 获取控件文本 | `control` (str)：控件标识符 | str：控件文本 |
| `close()` | 关闭应用程序 | 无 | `None` |

**使用示例**：

```python
from utils.automation import AutomationLib

# 使用PyWinAuto桌面自动化库
with AutomationLib(lib_type="desktop", driver_type="pywinauto") as desktop_lib:
    # 启动记事本
    desktop_lib.start_app("notepad.exe")
    
    # 查找窗口
    window = desktop_lib.find_window("无标题 - 记事本")
    
    # 输入文本
    window.send_keys("Hello, World!")
    
    # 关闭应用
    desktop_lib.close()
```

### 5.5 移动自动化库

#### 初始化参数

| 参数 | 说明 | 可选值 | 默认值 |
|------|------|--------|--------|
| `driver_type` | 移动驱动类型 | "appium" | "appium" |
| `device_name` | 设备名称 | str | None |
| `platform_name` | 平台名称 | "Android", "iOS" | None |
| `app` | 应用路径 | str | None |
| `automation_name` | 自动化名称 | "UiAutomator2", "XCUITest" | None |

#### 核心方法

| 方法 | 功能 | 参数 | 返回值 |
|------|------|------|--------|
| `find_element(selector, by="id")` | 查找单个元素 | `selector` (str)：元素选择器<br>`by` (str)：定位方式 | 元素对象 |
| `click(selector, by="id")` | 点击元素 | `selector` (str)：元素选择器<br>`by` (str)：定位方式 | `None` |
| `send_keys(selector, keys, by="id")` | 输入文本 | `selector` (str)：元素选择器<br>`keys` (str)：要输入的文本<br>`by` (str)：定位方式 | `None` |
| `get_text(selector, by="id")` | 获取元素文本 | `selector` (str)：元素选择器<br>`by` (str)：定位方式 | str：元素文本 |
| `screenshot(file_path)` | 截图 | `file_path` (str)：截图保存路径 | `None` |
| `close()` | 关闭驱动 | 无 | `None` |

**使用示例**：

```python
from utils.automation import AutomationLib

# 使用Appium移动自动化库
with AutomationLib(lib_type="mobile", driver_type="appium", 
                   device_name="emulator-5554", 
                   platform_name="Android", 
                   app="path/to/app.apk") as mobile_lib:
    # 点击元素
    mobile_lib.click("com.example.app:id/login_button")
    
    # 输入文本
    mobile_lib.send_keys("com.example.app:id/username", "admin")
    mobile_lib.send_keys("com.example.app:id/password", "password")
    
    # 点击登录按钮
    mobile_lib.click("com.example.app:id/submit_button")
    
    # 截图
    mobile_lib.screenshot("mobile_login_result.png")
```

## 6. 配置模块 (config/setting.py)

### 6.1 模块概述

配置模块定义了框架的全局配置变量。

### 6.2 核心变量

| 变量名 | 类型 | 说明 |
|--------|------|------|
| `BASE_DIR` | str | 项目根目录路径 |
| `CONFIG_FILE` | str | 配置文件路径 |
| `LOG_FILE` | str | 日志文件路径 |
| `ENV` | str | 当前环境，如"test"、"dev"、"production" |
| `BASE_URL` | str | 基础URL |

**使用示例**：

```python
from config.setting import BASE_DIR, ENV, BASE_URL

print(f"项目根目录: {BASE_DIR}")
print(f"当前环境: {ENV}")
print(f"基础URL: {BASE_URL}")
```

## 7. 自动化库子模块

### 7.1 Web自动化子模块

#### `selenium_lib.py`

**功能**：Selenium Web自动化库封装

#### `playwright_lib.py`

**功能**：Playwright Web自动化库封装

### 7.2 桌面自动化子模块

#### `pywinauto_lib.py`

**功能**：PyWinAuto桌面自动化库封装

### 7.3 移动自动化子模块

#### `appium_lib.py`

**功能**：Appium移动自动化库封装

## 8. 错误处理

### 8.1 常见异常

| 异常类型 | 说明 | 可能的原因 |
|----------|------|------------|
| `FileNotFoundError` | 文件不存在 | 文件路径错误或文件被删除 |
| `yaml.YAMLError` | YAML格式错误 | YAML文件语法错误 |
| `json.JSONDecodeError` | JSON格式错误 | JSON文件语法错误 |
| `ValueError` | 值错误 | 不支持的参数值 |
| `TypeError` | 类型错误 | 参数类型不匹配 |
| `DatabaseError` | 数据库错误 | SQL语句错误或数据库连接问题 |

### 8.2 异常处理最佳实践

```python
from utils.read_yaml import read_yaml_file
from utils.logger import logger

try:
    # 尝试读取配置文件
    config = read_yaml_file("config/config.yaml")
except FileNotFoundError as e:
    logger.error(f"配置文件不存在: {e}")
    # 处理异常，如使用默认配置
    config = {"base_url": "https://default.example.com"}
except yaml.YAMLError as e:
    logger.error(f"YAML格式错误: {e}")
    # 处理异常，如使用默认配置
    config = {"base_url": "https://default.example.com"}
except Exception as e:
    logger.error(f"读取配置文件失败: {e}")
    # 处理异常，如使用默认配置
    config = {"base_url": "https://default.example.com"}
```

## 9. 版本信息

| 模块 | 版本 | 说明 |
|------|------|------|
| 框架核心 | 1.0.0 | 初始版本 |
| 配置管理 | 1.0.0 | 支持YAML配置文件读取 |
| 日志管理 | 1.0.0 | 支持多级别日志记录 |
| 数据库操作 | 1.0.0 | 支持SQLite、MySQL、PostgreSQL |
| 测试用例读取 | 1.0.0 | 支持YAML、JSON、Excel、Markdown |
| 自动化库 | 1.0.0 | 支持Web、桌面、移动自动化 |

## 10. 兼容性说明

- Python 3.12+ 兼容
- Windows、Linux、macOS 兼容
- 支持多种浏览器：Chrome、Firefox、Edge
- 支持多种数据库：SQLite、MySQL、PostgreSQL
- 支持多种自动化工具：Selenium、Playwright、PyWinAuto、Appium

---

**文档版本**：1.0
**创建日期**：2025-12-25
**更新日期**：2025-12-25