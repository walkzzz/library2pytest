# 自动化测试框架安装说明

## 1. 环境要求

### 1.1 操作系统
- Windows 10/11
- Linux (Ubuntu 20.04+, CentOS 7+)
- macOS (10.15+)

### 1.2 Python版本
- Python 3.12 或更高版本
- 建议使用最新稳定版Python

### 1.3 其他依赖
- Git（用于克隆代码仓库）
- 浏览器驱动（用于Web自动化测试，根据需要安装）
  - ChromeDriver（Chrome浏览器）
  - GeckoDriver（Firefox浏览器）
  - EdgeDriver（Edge浏览器）

## 2. 安装步骤

### 2.1 克隆代码仓库

```bash
# HTTPS方式
git clone https://github.com/your-repo/library2pytest.git

# SSH方式（如果配置了SSH密钥）
git clone git@github.com:your-repo/library2pytest.git

# 进入项目目录
cd library2pytest
```

### 2.2 创建虚拟环境

#### Windows平台
```powershell
# 使用venv创建虚拟环境
python -m venv venv

# 激活虚拟环境
venv\Scripts\activate
```

#### Linux/macOS平台
```bash
# 使用venv创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate
```

### 2.3 安装项目依赖

```bash
# 安装基本依赖
pip install -r requirements.txt

# 安装开发依赖（可选）
pip install -r requirements-dev.txt
```

### 2.4 安装浏览器驱动（可选）

#### ChromeDriver
1. 查看Chrome浏览器版本
2. 下载对应版本的ChromeDriver：https://chromedriver.chromium.org/downloads
3. 将ChromeDriver解压后放在系统PATH目录下

#### GeckoDriver
1. 下载GeckoDriver：https://github.com/mozilla/geckodriver/releases
2. 将GeckoDriver解压后放在系统PATH目录下

#### EdgeDriver
1. 查看Edge浏览器版本
2. 下载对应版本的EdgeDriver：https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/
3. 将EdgeDriver解压后放在系统PATH目录下

## 3. 验证安装

### 3.1 运行基本测试

```bash
# 运行所有测试用例
pytest

# 运行特定测试模块
pytest test_cases/test_example.py

# 运行单个测试用例
pytest test_cases/test_example.py::TestFramework::test_config_loading
```

### 3.2 验证框架核心功能

```bash
# 验证配置管理功能
python -c "from utils.read_yaml import read_yaml_file; print('配置管理功能正常')"

# 验证日志管理功能
python -c "from utils.logger import logger; logger.info('日志功能正常'); print('日志管理功能正常')"

# 验证数据库操作功能
python -c "from utils.db import db; print('数据库操作功能正常')"

# 验证测试用例读取功能
python -c "from utils.testcase_reader import testcase_reader; print('测试用例读取功能正常')"
```

## 4. 环境变量配置（可选）

### 4.1 配置文件路径

可以通过环境变量指定配置文件路径：

```bash
# Windows
set CONFIG_FILE=config/config.yaml

# Linux/macOS
export CONFIG_FILE=config/config.yaml
```

### 4.2 日志级别配置

可以通过环境变量调整日志级别：

```bash
# Windows
set LOG_LEVEL=DEBUG

# Linux/macOS
export LOG_LEVEL=DEBUG
```

## 5. 常见问题解决

### 5.1 Python版本不兼容

**问题**：安装依赖时出现版本不兼容错误
**解决**：升级Python到3.12或更高版本

### 5.2 浏览器驱动找不到

**问题**：运行Web自动化测试时提示找不到浏览器驱动
**解决**：
1. 确保浏览器驱动已正确安装
2. 确保驱动版本与浏览器版本匹配
3. 将驱动路径添加到系统PATH环境变量

### 5.3 依赖安装失败

**问题**：pip安装依赖时失败
**解决**：
1. 升级pip版本：`pip install --upgrade pip`
2. 使用国内镜像源：`pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`
3. 检查网络连接

### 5.4 测试运行失败

**问题**：运行测试时出现失败
**解决**：
1. 检查测试用例是否正确
2. 检查配置文件是否正确
3. 查看日志文件获取详细错误信息

## 6. 卸载框架

### 6.1 退出虚拟环境

```bash
# Windows/Linux/macOS
deactivate
```

### 6.2 删除项目目录

```bash
# Windows
rmdir /s /q library2pytest

# Linux/macOS
rm -rf library2pytest
```

## 7. 升级框架

### 7.1 从Git仓库更新

```bash
# 进入项目目录
cd library2pytest

# 拉取最新代码
git pull origin main

# 更新依赖
pip install -r requirements.txt --upgrade
```

## 8. 联系方式

如果在安装过程中遇到问题，可以通过以下方式获取帮助：

- 项目Issue：https://github.com/your-repo/library2pytest/issues
- 邮件：contact@example.com
- 文档：https://your-repo.github.io/library2pytest/

---

**文档版本**：1.0
**创建日期**：2025-12-25
**更新日期**：2025-12-25