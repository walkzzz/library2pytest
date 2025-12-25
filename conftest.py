import pytest
# import allure
import os
from utils.logger import logger
# from config.setting import BASE_DIR, REPORT_DIR


@pytest.fixture(scope="session", autouse=True)
def setup_session():
    """
    会话级别的前置处理
    在所有测试用例执行前执行一次
    """
    logger.info("="*50)
    logger.info("开始执行测试会话")
    # logger.info(f"项目根目录: {BASE_DIR}")
    # logger.info(f"报告目录: {REPORT_DIR}")
    logger.info("="*50)
    
    # # 确保报告目录存在
    # if not os.path.exists(REPORT_DIR):
    #     os.makedirs(REPORT_DIR)
    
    yield
    
    logger.info("="*50)
    logger.info("测试会话执行完成")
    logger.info("="*50)


@pytest.fixture(scope="module", autouse=True)
def setup_module(request):
    """
    模块级别的前置处理
    在每个测试模块执行前执行一次
    """
    module_name = request.module.__name__
    logger.info(f"开始执行模块: {module_name}")
    
    yield
    
    logger.info(f"模块执行完成: {module_name}")


@pytest.fixture(scope="function", autouse=True)
def setup_function(request):
    """
    函数级别的前置处理
    在每个测试用例执行前执行一次
    """
    test_name = request.node.name
    logger.info(f"开始执行测试用例: {test_name}")
    
    # 记录测试用例名称到allure报告
    # allure.dynamic.title(test_name)
    
    yield
    
    logger.info(f"测试用例执行完成: {test_name}")


# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     """
#     钩子函数，用于获取测试结果并添加到allure报告
#     """
#     outcome = yield
#     report = outcome.get_result()
#     
#     # 添加测试用例的标签信息
#     if report.when == "call":
#         # 添加测试用例的执行状态
#         # allure.dynamic.description(f"测试结果: {report.outcome}")
#         
#         # 如果测试失败，添加错误信息
#         if report.failed:
#             pass
#             # allure.dynamic.attachment(
#             #     body=str(call.excinfo),
#             #     name="错误信息",
#             #     attachment_type=allure.attachment_type.TEXT
#             # )


def pytest_configure(config):
    """
    配置pytest
    """
    # 注册自定义标记
    config.addinivalue_line(
        "markers", "smoke: 冒烟测试用例"
    )
    config.addinivalue_line(
        "markers", "regression: 回归测试用例"
    )
    config.addinivalue_line(
        "markers", "api: API测试用例"
    )
    config.addinivalue_line(
        "markers", "web: Web自动化测试用例"
    )
    config.addinivalue_line(
        "markers", "desktop: 桌面自动化测试用例"
    )
    config.addinivalue_line(
        "markers", "mobile: 移动自动化测试用例"
    )


def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """
    调整终端宽度，确保测试结果总结行不会被截断
    """
    # 设置终端宽度为120，这样测试结果总结行就不会被截断了
    if hasattr(terminalreporter, '_tw'):
        terminalreporter._tw.fullwidth = 120


def pytest_ignore_collect(collection_path, config):
    """
    忽略某些文件或目录的收集
    """
    # 忽略__pycache__目录
    if "__pycache__" in str(collection_path):
        return True
    return False


# def pytest_bdd_before_scenario(request, feature, scenario):
#     """
#     BDD场景执行前的钩子函数（如果使用pytest-bdd）
#     """
#     logger.info(f"开始执行BDD场景: {scenario.name}")


# def pytest_bdd_after_scenario(request, feature, scenario):
#     """
#     BDD场景执行后的钩子函数（如果使用pytest-bdd）
#     """
#     logger.info(f"BDD场景执行完成: {scenario.name}")
