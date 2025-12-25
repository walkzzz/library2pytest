import os
import json
import yaml
import pandas as pd
from openpyxl import load_workbook
import markdown
from markdown.extensions.tables import TableExtension
from bs4 import BeautifulSoup
from utils.logger import logger


class TestCaseReader:
    """
    测试用例读取类
    支持Excel、JSON和Markdown三种格式的测试用例读取
    """
    
    def __init__(self):
        self.logger = logger
    
    def read_testcases(self, file_path):
        """
        统一的测试用例读取接口
        :param file_path: 测试用例文件路径
        :return: 测试用例列表
        """
        if not os.path.exists(file_path):
            self.logger.error(f"测试用例文件不存在: {file_path}")
            raise FileNotFoundError(f"测试用例文件不存在: {file_path}")
        
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext == '.xlsx':
            return self._read_excel(file_path)
        elif file_ext == '.json':
            return self._read_json(file_path)
        elif file_ext == '.md':
            return self._read_markdown(file_path)
        elif file_ext in ['.yaml', '.yml']:
            return self._read_yaml(file_path)
        else:
            self.logger.error(f"不支持的测试用例文件格式: {file_ext}")
            raise ValueError(f"不支持的测试用例文件格式: {file_ext}")
    
    def _read_yaml(self, file_path):
        """
        读取YAML格式的测试用例
        :param file_path: YAML文件路径
        :return: 测试用例列表
        """
        self.logger.info(f"读取YAML测试用例文件: {file_path}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                # 使用safe_load_all处理多文档YAML文件
                yaml_documents = list(yaml.safe_load_all(f))
            
            testcases = []
            
            # 遍历所有文档
            for doc in yaml_documents:
                # 如果文档是列表，直接遍历测试用例
                if isinstance(doc, list):
                    for yaml_testcase in doc:
                        if isinstance(yaml_testcase, dict):
                            # 映射YAML字段到标准测试用例字段
                            standard_testcase = {
                                'id': yaml_testcase.get('test_case_id'),
                                'module': yaml_testcase.get('test_case_id').split('_')[1] if 'test_case_id' in yaml_testcase else None,
                                'title': yaml_testcase.get('test_objective'),
                                'precondition': yaml_testcase.get('preconditions'),
                                'steps': yaml_testcase.get('test_steps'),
                                'expected_result': yaml_testcase.get('expected_results'),
                                'test_data': yaml_testcase.get('test_data'),
                                'priority': yaml_testcase.get('priority'),
                                'test_type': yaml_testcase.get('test_type'),
                                'actual_result': ''
                            }
                            testcases.append(standard_testcase)
                # 如果文档是字典，检查是否是测试用例
                elif isinstance(doc, dict):
                    if 'test_case_id' in doc:
                        # 单个测试用例
                        standard_testcase = {
                            'id': doc.get('test_case_id'),
                            'module': doc.get('test_case_id').split('_')[1] if 'test_case_id' in doc else None,
                            'title': doc.get('test_objective'),
                            'precondition': doc.get('preconditions'),
                            'steps': doc.get('test_steps'),
                            'expected_result': doc.get('expected_results'),
                            'test_data': doc.get('test_data'),
                            'priority': doc.get('priority'),
                            'test_type': doc.get('test_type'),
                            'actual_result': ''
                        }
                        testcases.append(standard_testcase)
            
            self.logger.info(f"成功读取{len(testcases)}条YAML测试用例")
            return testcases
        except yaml.YAMLError as e:
            self.logger.error(f"YAML格式错误: {e}")
            raise
        except Exception as e:
            self.logger.error(f"读取YAML测试用例失败: {e}")
            raise
    
    def _read_excel(self, file_path):
        """
        读取Excel格式的测试用例
        :param file_path: Excel文件路径
        :return: 测试用例列表
        """
        self.logger.info(f"读取Excel测试用例文件: {file_path}")
        
        try:
            # 使用pandas读取Excel文件
            df = pd.read_excel(file_path, engine='openpyxl')
            
            # 转换为测试用例列表
            testcases = []
            for index, row in df.iterrows():
                testcase = {
                    'id': row.get('用例ID'),
                    'module': row.get('测试模块'),
                    'title': row.get('测试标题'),
                    'precondition': row.get('前置条件'),
                    'steps': row.get('操作步骤'),
                    'expected_result': row.get('预期结果'),
                    'priority': row.get('优先级'),
                    'actual_result': row.get('实际结果')
                }
                testcases.append(testcase)
            
            self.logger.info(f"成功读取{len(testcases)}条Excel测试用例")
            return testcases
        except Exception as e:
            self.logger.error(f"读取Excel测试用例失败: {e}")
            raise
    
    def _read_json(self, file_path):
        """
        读取JSON格式的测试用例
        :param file_path: JSON文件路径
        :return: 测试用例列表
        """
        self.logger.info(f"读取JSON测试用例文件: {file_path}")
        
        try:
            # 尝试使用utf-8编码读取，如果失败则使用gbk编码
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
            except UnicodeDecodeError:
                with open(file_path, 'r', encoding='gbk') as f:
                    data = json.load(f)
            
            # 处理新的JSON结构：按模块分类的测试用例对象
            raw_testcases = []
            if isinstance(data, dict):
                # 遍历所有模块，合并测试用例
                for module_name, module_testcases in data.items():
                    for testcase in module_testcases:
                        # 添加模块名称到测试用例中
                        testcase['测试模块'] = module_name
                        raw_testcases.append(testcase)
            elif isinstance(data, list):
                # 兼容旧的列表格式
                raw_testcases = data
            else:
                self.logger.error(f"JSON测试用例文件格式错误，必须是列表或按模块分类的对象")
                raise ValueError(f"JSON测试用例文件格式错误")
            
            # 映射中文字段名到英文字段名
            testcases = []
            for testcase in raw_testcases:
                mapped_testcase = {
                    'id': testcase.get('用例ID'),
                    'module': testcase.get('测试模块'),
                    'title': testcase.get('测试标题'),
                    'precondition': testcase.get('前置条件'),
                    'steps': testcase.get('操作步骤'),
                    'expected_result': testcase.get('预期结果'),
                    'priority': testcase.get('优先级'),
                    'actual_result': testcase.get('实际结果')
                }
                testcases.append(mapped_testcase)
            
            self.logger.info(f"成功读取{len(testcases)}条JSON测试用例")
            return testcases
        except json.JSONDecodeError as e:
            self.logger.error(f"JSON格式错误: {e}")
            raise
        except Exception as e:
            self.logger.error(f"读取JSON测试用例失败: {e}")
            raise
    
    def _read_markdown(self, file_path):
        """
        读取Markdown格式的测试用例
        :param file_path: Markdown文件路径
        :return: 测试用例列表
        """
        self.logger.info(f"读取Markdown测试用例文件: {file_path}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                md_content = f.read()
            
            # 转换Markdown为HTML
            html = markdown.markdown(md_content, extensions=[TableExtension()])
            
            # 使用BeautifulSoup解析HTML
            soup = BeautifulSoup(html, 'html.parser')
            
            # 查找所有表格
            tables = soup.find_all('table')
            
            testcases = []
            
            for table in tables:
                # 获取表头
                headers = []
                header_row = table.find('tr')
                if header_row:
                    header_cells = header_row.find_all(['th', 'td'])
                    headers = [cell.get_text().strip() for cell in header_cells]
                
                # 获取数据行
                data_rows = table.find_all('tr')[1:]  # 跳过表头行
                
                for row in data_rows:
                    cells = row.find_all(['th', 'td'])
                    row_data = [cell.get_text().strip() for cell in cells]
                    
                    # 转换为测试用例字典
                    testcase = {}
                    for i, header in enumerate(headers):
                        if i < len(row_data):
                            testcase[header] = row_data[i]
                    
                    # 映射到标准测试用例字段
                    standard_testcase = {
                        'id': testcase.get('用例ID'),
                        'module': testcase.get('测试模块'),
                        'title': testcase.get('测试标题'),
                        'precondition': testcase.get('前置条件'),
                        'steps': testcase.get('操作步骤'),
                        'expected_result': testcase.get('预期结果'),
                        'priority': testcase.get('优先级'),
                        'actual_result': testcase.get('实际结果')
                    }
                    
                    testcases.append(standard_testcase)
            
            self.logger.info(f"成功读取{len(testcases)}条Markdown测试用例")
            return testcases
        except Exception as e:
            self.logger.error(f"读取Markdown测试用例失败: {e}")
            raise
    
    def write_testcase_result(self, file_path, testcase_id, actual_result):
        """
        写入测试用例实际结果
        :param file_path: 测试用例文件路径
        :param testcase_id: 测试用例ID
        :param actual_result: 实际结果
        """
        self.logger.info(f"写入测试用例结果，文件: {file_path}, 用例ID: {testcase_id}, 实际结果: {actual_result}")
        
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext == '.json':
            # 直接读取原始JSON数据，不进行字段映射
            try:
                # 尝试使用utf-8编码读取，如果失败则使用gbk编码
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        raw_data = json.load(f)
                except UnicodeDecodeError:
                    with open(file_path, 'r', encoding='gbk') as f:
                        raw_data = json.load(f)
                
                # 确保数据是列表格式
                if isinstance(raw_data, dict):
                    # 如果是字典格式，尝试获取testcases字段
                    testcases = raw_data.get('testcases', [])
                elif isinstance(raw_data, list):
                    testcases = raw_data
                else:
                    self.logger.error(f"JSON测试用例文件格式错误，必须是列表或包含testcases字段的字典")
                    raise ValueError(f"JSON测试用例文件格式错误")
                
                # 更新实际结果
                for testcase in testcases:
                    if testcase.get('用例ID') == testcase_id:
                        testcase['实际结果'] = actual_result
                        break
                
                # 写回文件
                self._write_json(file_path, testcases)
            except Exception as e:
                self.logger.error(f"写入JSON测试用例结果失败: {e}")
                raise
        # Excel和Markdown的写回功能可以根据需要扩展
    
    def _write_json(self, file_path, testcases):
        """
        写入JSON格式的测试用例
        :param file_path: JSON文件路径
        :param testcases: 测试用例列表
        """
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(testcases, f, ensure_ascii=False, indent=2)
            self.logger.info(f"成功写入{len(testcases)}条测试用例到JSON文件: {file_path}")
        except Exception as e:
            self.logger.error(f"写入JSON测试用例失败: {e}")
            raise


# 创建默认测试用例读取器实例
testcase_reader = TestCaseReader()
