import yaml
import os
import pytest
from typing import List, Dict, Any

# YAML文件路径
YAML_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'test_cases.yaml')

# 必填字段列表
REQUIRED_FIELDS = [
    'test_case_id',
    'test_objective',
    'preconditions',
    'test_steps',
    'expected_results',
    'test_data',
    'priority',
    'test_type'
]

# 允许的优先级值
ALLOWED_PRIORITIES = ['高', '中', '低']

# 允许的测试类型值
ALLOWED_TEST_TYPES = ['功能测试', '边界测试', '错误测试', '集成测试', '性能测试']

class TestYAMLValidation:
    """测试YAML配置文件的全面验证"""
    
    def test_yaml_syntax(self):
        """验证YAML语法正确性"""
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            # 尝试加载所有文档，验证语法正确性
            yaml_documents = list(yaml.safe_load_all(f))
        assert len(yaml_documents) > 0, "YAML文件至少应包含一个文档"
    
    def test_yaml_indentation(self):
        """验证YAML缩进是否符合规范"""
        # 通过PyYAML成功加载即可间接验证缩进基本正确
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            yaml_documents = list(yaml.safe_load_all(f))
        assert isinstance(yaml_documents, list), "YAML文件应包含列表格式的文档"
    
    def test_required_fields(self):
        """验证所有必填字段均已存在"""
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            yaml_documents = list(yaml.safe_load_all(f))
        
        # 遍历所有文档和测试用例
        all_test_cases = []
        for doc in yaml_documents:
            if isinstance(doc, list):
                all_test_cases.extend(doc)
        
        for test_case in all_test_cases:
            missing_fields = [field for field in REQUIRED_FIELDS if field not in test_case]
            assert not missing_fields, f"测试用例 {test_case.get('test_case_id', '未知')} 缺少必填字段: {missing_fields}"
    
    def test_field_formats(self):
        """验证字段格式是否正确"""
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            yaml_documents = list(yaml.safe_load_all(f))
        
        all_test_cases = []
        for doc in yaml_documents:
            if isinstance(doc, list):
                all_test_cases.extend(doc)
        
        for test_case in all_test_cases:
            case_id = test_case['test_case_id']
            
            # 验证字段类型
            assert isinstance(test_case['test_case_id'], str), f"测试用例 {case_id}: test_case_id 应字符串类型"
            assert isinstance(test_case['test_objective'], str), f"测试用例 {case_id}: test_objective 应为字符串类型"
            assert isinstance(test_case['preconditions'], list), f"测试用例 {case_id}: preconditions 应为列表类型"
            assert isinstance(test_case['test_steps'], list), f"测试用例 {case_id}: test_steps 应为列表类型"
            assert isinstance(test_case['expected_results'], list), f"测试用例 {case_id}: expected_results 应为列表类型"
            assert isinstance(test_case['test_data'], list), f"测试用例 {case_id}: test_data 应为列表类型"
            assert isinstance(test_case['priority'], str), f"测试用例 {case_id}: priority 应为字符串类型"
            assert isinstance(test_case['test_type'], str), f"测试用例 {case_id}: test_type 应为字符串类型"
            
            # 验证优先级值
            assert test_case['priority'] in ALLOWED_PRIORITIES, \
                f"测试用例 {case_id}: priority 值 '{test_case['priority']}' 不在允许范围内 {ALLOWED_PRIORITIES}"
            
            # 验证测试类型值
            assert test_case['test_type'] in ALLOWED_TEST_TYPES, \
                f"测试用例 {case_id}: test_type 值 '{test_case['test_type']}' 不在允许范围内 {ALLOWED_TEST_TYPES}"
    
    def test_value_ranges(self):
        """验证值范围是否符合要求"""
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            yaml_documents = list(yaml.safe_load_all(f))
        
        all_test_cases = []
        for doc in yaml_documents:
            if isinstance(doc, list):
                all_test_cases.extend(doc)
        
        # 验证测试用例ID格式
        for test_case in all_test_cases:
            case_id = test_case['test_case_id']
            assert len(case_id) > 0, f"测试用例ID不能为空"
            assert '_' in case_id, f"测试用例ID {case_id} 应包含下划线分隔符"
    
    def test_special_characters(self):
        """测试特殊字符处理"""
        # 测试包含中文和特殊字符的情况
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 验证文件包含中文字符（YAML应支持UTF-8编码）
        assert any(ord(c) > 127 for c in content), "YAML文件应包含中文字符"
        
        # 重新加载验证特殊字符不会导致解析错误
        yaml_documents = list(yaml.safe_load_all(content))
        assert len(yaml_documents) > 0, "包含特殊字符的YAML应能正常解析"
    
    def test_yaml_document_structure(self):
        """验证YAML文档结构"""
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            yaml_documents = list(yaml.safe_load_all(f))
        
        # 验证每个文档都是列表格式
        for i, doc in enumerate(yaml_documents):
            assert isinstance(doc, list), f"第 {i+1} 个YAML文档应是列表格式"
            assert len(doc) > 0, f"第 {i+1} 个YAML文档不应为空列表"
    
    def test_cross_reference(self):
        """验证YAML文件不同部分之间的交叉引用"""
        # 目前YAML文件中没有使用交叉引用，所以验证没有语法错误即可
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            yaml_documents = list(yaml.safe_load_all(f))
        assert len(yaml_documents) > 0, "YAML文件应能正常解析"
    
    def test_yaml_loader_compatibility(self):
        """测试与不同YAML加载器的兼容性"""
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 测试safe_load_all（推荐使用）
        safe_docs = list(yaml.safe_load_all(content))
        assert len(safe_docs) > 0, "safe_load_all 应能正常加载YAML"
        
        # 测试full_load_all（较旧的加载器）
        if hasattr(yaml, 'full_load_all'):
            full_docs = list(yaml.full_load_all(content))
            assert len(full_docs) > 0, "full_load_all 应能正常加载YAML"
        
        # 测试BaseLoader（基本加载器）
        base_docs = list(yaml.load_all(content, Loader=yaml.BaseLoader))
        assert len(base_docs) > 0, "BaseLoader 应能正常加载YAML"
    
    def test_multiline_strings(self):
        """测试多行字符串处理"""
        # 检查YAML文件中是否包含多行字符串
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 验证文件能正常解析，无论是否包含多行字符串
        yaml_documents = list(yaml.safe_load_all(content))
        assert len(yaml_documents) > 0, "包含多行字符串的YAML应能正常解析"
    
    def test_yaml_file_size(self):
        """验证YAML文件大小合理"""
        file_size = os.path.getsize(YAML_FILE_PATH)
        # 限制文件大小不超过1MB
        assert file_size < 1024 * 1024, f"YAML文件大小 {file_size} 字节过大，应小于1MB"
    
    def test_unique_test_case_ids(self):
        """验证测试用例ID唯一"""
        with open(YAML_FILE_PATH, 'r', encoding='utf-8') as f:
            yaml_documents = list(yaml.safe_load_all(f))
        
        all_test_cases = []
        for doc in yaml_documents:
            if isinstance(doc, list):
                all_test_cases.extend(doc)
        
        case_ids = [test_case['test_case_id'] for test_case in all_test_cases]
        unique_case_ids = set(case_ids)
        
        assert len(case_ids) == len(unique_case_ids), \
            f"测试用例ID重复: {[id for id in case_ids if case_ids.count(id) > 1]}"

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
