import os
import pytest
from utils.testcase_reader import testcase_reader


@pytest.mark.api
class TestReadUpdatedJson:
    """
    测试读取更新后的 JSON 测试用例文件
    """
    
    def test_read_updated_json_testcases(self):
        """
        测试读取更新后的 JSON 格式测试用例
        """
        # 读取项目中的 test_cases.json 文件
        json_file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'test_cases.json')
        
        # 读取测试用例
        testcases = testcase_reader.read_testcases(json_file_path)
        
        # 验证读取结果
        assert len(testcases) > 0, "应该读取到至少一条测试用例"
        
        # 验证每条测试用例都包含必要的字段
        for testcase in testcases:
            assert 'id' in testcase, "测试用例应该包含 id 字段"
            assert 'module' in testcase, "测试用例应该包含 module 字段"
            assert 'title' in testcase, "测试用例应该包含 title 字段"
            assert 'precondition' in testcase, "测试用例应该包含 precondition 字段"
            assert 'steps' in testcase, "测试用例应该包含 steps 字段"
            assert 'expected_result' in testcase, "测试用例应该包含 expected_result 字段"
            assert 'priority' in testcase, "测试用例应该包含 priority 字段"
        
        # 验证读取到所有模块的测试用例
        modules = set(testcase['module'] for testcase in testcases)
        expected_modules = {'配置管理', '日志管理', '数据库操作', '自动化库', '测试用例读取'}
        assert modules == expected_modules, f"应该读取到所有模块的测试用例，实际读取到: {modules}"
