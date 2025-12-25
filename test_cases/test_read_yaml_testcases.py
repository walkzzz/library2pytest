import os
import pytest
from utils.logger import logger
from utils.testcase_reader import testcase_reader


@pytest.mark.api
class TestReadYamlTestcases:
    """
    测试读取YAML格式测试用例
    """
    
    def test_read_yaml_testcases(self):
        """
        测试读取YAML格式测试用例
        """
        logger.info("开始测试读取YAML格式测试用例")
        
        # 读取项目中的YAML测试用例文件
        yaml_file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'test_cases.yaml')
        
        # 读取测试用例
        testcases = testcase_reader.read_testcases(yaml_file_path)
        
        # 验证读取结果
        assert testcases is not None, "读取YAML测试用例失败，返回结果为None"
        assert isinstance(testcases, list), "读取YAML测试用例失败，返回结果不是列表"
        assert len(testcases) > 0, "读取YAML测试用例失败，返回结果为空列表"
        
        # 验证每条测试用例都包含必要的字段
        for testcase in testcases:
            assert 'id' in testcase, "测试用例缺少id字段"
            assert 'title' in testcase, "测试用例缺少title字段"
            assert 'precondition' in testcase, "测试用例缺少precondition字段"
            assert 'steps' in testcase, "测试用例缺少steps字段"
            assert 'expected_result' in testcase, "测试用例缺少expected_result字段"
            assert 'test_data' in testcase, "测试用例缺少test_data字段"
            assert 'priority' in testcase, "测试用例缺少priority字段"
            assert 'test_type' in testcase, "测试用例缺少test_type字段"
        
        logger.info(f"成功读取{len(testcases)}条YAML测试用例")
        logger.info(f"第一条测试用例: {testcases[0]}")
    
    def test_read_yaml_testcases_by_module(self):
        """
        测试按模块读取YAML格式测试用例
        """
        logger.info("开始测试按模块读取YAML格式测试用例")
        
        # 读取项目中的YAML测试用例文件
        yaml_file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'test_cases.yaml')
        
        # 读取测试用例
        testcases = testcase_reader.read_testcases(yaml_file_path)
        
        # 按模块分组测试用例
        module_testcases = {}
        for testcase in testcases:
            # 从id中提取模块信息（如TC_CONFIG_001 -> CONFIG）
            module = testcase['id'].split('_')[1]
            if module not in module_testcases:
                module_testcases[module] = []
            module_testcases[module].append(testcase)
        
        # 验证至少包含一个模块
        assert len(module_testcases) > 0, "按模块分组测试用例失败，没有找到任何模块"
        
        logger.info(f"成功按模块分组测试用例，共{len(module_testcases)}个模块")
        for module, cases in module_testcases.items():
            logger.info(f"模块{module}包含{len(cases)}条测试用例")
    
    def test_read_yaml_testcases_by_priority(self):
        """
        测试按优先级读取YAML格式测试用例
        """
        logger.info("开始测试按优先级读取YAML格式测试用例")
        
        # 读取项目中的YAML测试用例文件
        yaml_file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'test_cases.yaml')
        
        # 读取测试用例
        testcases = testcase_reader.read_testcases(yaml_file_path)
        
        # 按优先级分组测试用例
        priority_testcases = {}
        for testcase in testcases:
            priority = testcase['priority']
            if priority not in priority_testcases:
                priority_testcases[priority] = []
            priority_testcases[priority].append(testcase)
        
        # 验证至少包含一个优先级
        assert len(priority_testcases) > 0, "按优先级分组测试用例失败，没有找到任何优先级"
        
        logger.info(f"成功按优先级分组测试用例，共{len(priority_testcases)}个优先级")
        for priority, cases in priority_testcases.items():
            logger.info(f"优先级{priority}包含{len(cases)}条测试用例")
    
    def test_read_yaml_testcases_by_type(self):
        """
        测试按类型读取YAML格式测试用例
        """
        logger.info("开始测试按类型读取YAML格式测试用例")
        
        # 读取项目中的YAML测试用例文件
        yaml_file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'test_cases.yaml')
        
        # 读取测试用例
        testcases = testcase_reader.read_testcases(yaml_file_path)
        
        # 按类型分组测试用例
        type_testcases = {}
        for testcase in testcases:
            test_type = testcase['test_type']
            if test_type not in type_testcases:
                type_testcases[test_type] = []
            type_testcases[test_type].append(testcase)
        
        # 验证至少包含一个类型
        assert len(type_testcases) > 0, "按类型分组测试用例失败，没有找到任何测试类型"
        
        logger.info(f"成功按类型分组测试用例，共{len(type_testcases)}种测试类型")
        for test_type, cases in type_testcases.items():
            logger.info(f"测试类型{test_type}包含{len(cases)}条测试用例")
