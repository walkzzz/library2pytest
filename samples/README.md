# 自动化测试框架示例代码

本目录包含了自动化测试框架的各种示例代码，演示如何使用框架进行不同类型的自动化测试。

## 目录结构

```
samples/
├── api/              # API测试示例
├── web/              # Web自动化测试示例
├── desktop/          # 桌面自动化测试示例
├── mobile/           # 移动自动化测试示例
└── README.md         # 示例说明文档
```

## 示例说明

### 1. API测试示例 (`api/`)

演示如何使用框架进行API测试，包括：
- GET请求测试
- POST请求测试
- 从YAML文件读取测试用例
- 参数化测试
- PUT和DELETE请求测试

**使用方法**：
```bash
# 运行API测试示例
pytest samples/api/test_api_example.py -v
```

### 2. Web自动化测试示例 (`web/`)

演示如何使用框架进行Web自动化测试，包括：
- 浏览器初始化测试
- 页面导航测试
- 元素定位和操作测试
- 截图功能测试
- JavaScript执行测试
- 浏览器窗口管理测试

**使用方法**：
```bash
# 运行Web自动化测试示例
pytest samples/web/test_web_example.py -v
```

### 3. 桌面自动化测试示例 (`desktop/`)

演示如何使用框架进行桌面应用自动化测试，包括：
- 记事本应用测试
- 计算器应用测试
- 桌面窗口管理测试
- 桌面应用菜单操作测试

**使用方法**：
```bash
# 运行桌面自动化测试示例
pytest samples/desktop/test_desktop_example.py -v
```

### 4. 移动自动化测试示例 (`mobile/`)

演示如何使用框架进行移动应用自动化测试，包括：
- Appium驱动初始化测试
- 移动应用基本操作测试
- 移动设备信息测试
- 移动元素定位测试
- 移动应用截图测试

**注意**：移动自动化测试需要配置Appium环境和模拟器/真机

**使用方法**：
```bash
# 运行移动自动化测试示例
pytest samples/mobile/test_mobile_example.py -v
```

## 环境要求

| 示例类型 | 环境要求 |
|----------|----------|
| API测试 | Python 3.12+<br>requests库 |
| Web自动化 | Python 3.12+<br>Selenium或Playwright |
| 桌面自动化 | Python 3.12+<br>PyWinAuto |
| 移动自动化 | Python 3.12+<br>Appium<br>Android SDK或iOS SDK<br>模拟器或真机 |

## 运行示例的通用命令

```bash
# 运行所有示例
pytest samples/ -v

# 运行特定类型的示例
pytest samples/api/ -v
pytest samples/web/ -v
pytest samples/desktop/ -v
pytest samples/mobile/ -v

# 生成Allure报告
pytest samples/ --alluredir=reports/allure
allure serve reports/allure

# 生成HTML报告
pytest samples/ --html=reports/html/samples_report.html --self-contained-html
```

## 示例代码特点

1. **全面覆盖**：涵盖API、Web、桌面、移动四种自动化测试类型
2. **清晰示例**：每个示例都有详细的注释和日志
3. **最佳实践**：遵循测试框架的最佳实践
4. **可扩展性**：示例代码可以轻松扩展到实际项目中
5. **报告集成**：集成Allure报告和HTML报告

## 注意事项

1. 运行示例前，请确保已安装所需的依赖库
2. Web自动化测试需要安装相应的浏览器驱动
3. 桌面自动化测试仅支持Windows平台
4. 移动自动化测试需要复杂的环境配置，建议先配置好Appium环境
5. 示例代码中的测试数据可能需要根据实际情况调整

## 扩展建议

1. 根据实际项目需求修改示例代码
2. 在示例基础上添加更多测试场景
3. 结合CI/CD流程自动化运行示例
4. 定期更新示例代码以保持与框架版本兼容

## 联系方式

如果在使用示例过程中遇到问题，欢迎提交Issue或联系框架维护人员。
