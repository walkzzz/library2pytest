import os
import pytest
# import allure
from utils.logger import logger
from utils.testcase_reader import testcase_reader


# @allure.feature("测试用例执行机制测试")
class TestTestCaseExecution:
    """
    测试用例执行机制测试类
    用于测试从不同格式文件读取测试用例并执行的功能
    """
    
    # @allure.story("测试用例读取测试")
    def test_read_json_testcases(self):
        """
        测试读取JSON格式测试用例
        """
        logger.info("开始测试读取JSON格式测试用例")
        
        # 创建测试用的JSON文件
        test_json_content = [
            {
                "用例ID": "TC001",
                "测试模块": "配置管理",
                "测试标题": "测试配置加载",
                "前置条件": "配置文件存在且格式正确",
                "操作步骤": "1. 加载配置文件\n2. 验证配置项",
                "预期结果": "配置加载成功，配置项正确",
                "优先级": "高",
                "实际结果": ""
            },
            {
                "用例ID": "TC002",
                "测试模块": "日志管理",
                "测试标题": "测试日志功能",
                "前置条件": "日志配置正确",
                "操作步骤": "1. 写入不同级别的日志\n2. 验证日志输出",
                "预期结果": "日志写入成功，格式正确",
                "优先级": "中",
                "实际结果": ""
            }
        ]
        
        # 创建临时JSON文件
        import tempfile
        import json
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(test_json_content, f, ensure_ascii=False, indent=2)
            temp_json_file = f.name
        
        try:
            # 读取JSON测试用例
            testcases = testcase_reader.read_testcases(temp_json_file)
            logger.info(f"成功读取JSON测试用例: {testcases}")
            assert len(testcases) == 2, f"应该读取到2条测试用例，实际读取到{len(testcases)}条"
            assert testcases[0]['id'] == "TC001", "第一条测试用例ID不正确"
            assert testcases[1]['module'] == "日志管理", "第二条测试用例模块不正确"
        finally:
            # 清理临时文件
            os.unlink(temp_json_file)
    
    # @allure.story("测试用例读取测试")
    def test_read_markdown_testcases(self):
        """
        测试读取Markdown格式测试用例
        """
        logger.info("开始测试读取Markdown格式测试用例")
        
        # 创建测试用的Markdown内容
        test_md_content = """# 测试用例文档

## 配置管理测试用例

| 用例ID | 测试模块 | 测试标题 | 前置条件 | 操作步骤 | 预期结果 | 优先级 | 实际结果 |
|--------|----------|----------|----------|----------|----------|--------|----------|
| TC001 | 配置管理 | 测试配置加载 | 配置文件存在且格式正确 | 1. 加载配置文件<br>2. 验证配置项 | 配置加载成功，配置项正确 | 高 | |
| TC002 | 日志管理 | 测试日志功能 | 日志配置正确 | 1. 写入不同级别的日志<br>2. 验证日志输出 | 日志写入成功，格式正确 | 中 | |
"""
        
        # 创建临时Markdown文件
        import tempfile
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False, encoding='utf-8') as f:
            f.write(test_md_content)
            temp_md_file = f.name
        
        try:
            # 读取Markdown测试用例
            testcases = testcase_reader.read_testcases(temp_md_file)
            logger.info(f"成功读取Markdown测试用例: {testcases}")
            assert len(testcases) >= 2, f"应该读取到至少2条测试用例，实际读取到{len(testcases)}条"
        finally:
            # 清理临时文件
            os.unlink(temp_md_file)
    
    # @allure.story("测试用例执行测试")
    @pytest.mark.parametrize("testcase_data", [
        {
            "用例ID": "TC001",
            "测试模块": "示例测试",
            "测试标题": "测试加法功能",
            "前置条件": "无",
            "操作步骤": "1. 执行1+1\n2. 验证结果",
            "预期结果": "结果等于2",
            "优先级": "高",
            "实际结果": ""
        },
        {
            "用例ID": "TC002",
            "测试模块": "示例测试",
            "测试标题": "测试减法功能",
            "前置条件": "无",
            "操作步骤": "1. 执行3-1\n2. 验证结果",
            "预期结果": "结果等于2",
            "优先级": "中",
            "实际结果": ""
        }
    ])
    def test_parametrize_testcase_execution(self, testcase_data):
        """
        测试使用参数化执行测试用例
        """
        logger.info(f"开始执行参数化测试用例: {testcase_data['测试标题']}")
        
        # 记录测试用例信息到allure报告
        # allure.dynamic.title(f"{testcase_data['测试标题']} ({testcase_data['用例ID']})")
        # allure.dynamic.description(f"测试模块: {testcase_data['测试模块']}\n前置条件: {testcase_data['前置条件']}\n操作步骤: {testcase_data['操作步骤']}\n预期结果: {testcase_data['预期结果']}")
        # allure.dynamic.severity(testcase_data['优先级'])
        
        # 模拟执行测试用例
        # with allure.step("执行测试步骤"):
        logger.info(f"执行测试步骤: {testcase_data['操作步骤']}")
        
        # 这里可以根据测试用例的操作步骤执行实际的测试逻辑
        # 例如：如果测试用例是测试加法，可以执行1+1并验证结果
        if "加法" in testcase_data['测试标题']:
            result = 1 + 1
            assert result == 2, f"加法测试失败，预期结果为2，实际结果为{result}"
        elif "减法" in testcase_data['测试标题']:
            result = 3 - 1
            assert result == 2, f"减法测试失败，预期结果为2，实际结果为{result}"
        
        # with allure.step("验证预期结果"):
        logger.info(f"验证预期结果: {testcase_data['预期结果']}")
        assert True, "测试用例执行成功"
        
        logger.info(f"参数化测试用例执行完成: {testcase_data['测试标题']}")
    
    # @allure.story("测试用例结果记录测试")
    def test_write_testcase_result(self):
        """
        测试写入测试用例实际结果
        """
        logger.info("开始测试写入测试用例实际结果")
        
        # 创建测试用的JSON文件
        test_json_content = [
            {
                "用例ID": "TC001",
                "测试模块": "配置管理",
                "测试标题": "测试配置加载",
                "前置条件": "配置文件存在且格式正确",
                "操作步骤": "1. 加载配置文件\n2. 验证配置项",
                "预期结果": "配置加载成功，配置项正确",
                "优先级": "高",
                "实际结果": ""
            }
        ]
        
        # 创建临时JSON文件
        import tempfile
        import json
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(test_json_content, f, ensure_ascii=False, indent=2)
            temp_json_file = f.name
        
        try:
            # 写入测试结果
            testcase_reader.write_testcase_result(temp_json_file, "TC001", "测试通过")
            
            # 读取文件验证结果
            with open(temp_json_file, 'r', encoding='utf-8') as f:
                updated_content = json.load(f)
            
            assert updated_content[0]['实际结果'] == "测试通过", "测试结果写入失败"
            logger.info("测试结果写入成功")
        finally:
            # 清理临时文件
            os.unlink(temp_json_file)
