import os
import sys
# 添加项目根目录到Python搜索路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from utils.logger import logger


def create_excel_testcases():
    """
    创建Excel格式的测试用例文件
    """
    logger.info("开始创建Excel测试用例文件")
    
    # 创建工作簿
    wb = openpyxl.Workbook()
    
    # 删除默认的工作表
    wb.remove(wb.active)
    
    # 测试用例数据
    testcase_data = {
        "配置管理": [
            {
                "用例ID": "TC_CONFIG_001",
                "测试标题": "测试配置文件加载",
                "前置条件": "配置文件存在且格式正确",
                "操作步骤": "1. 调用配置加载函数\n2. 验证返回的配置对象",
                "预期结果": "配置加载成功，返回的配置对象包含所有必要的配置项",
                "优先级": "高",
                "实际结果": ""
            },
            {
                "用例ID": "TC_CONFIG_002",
                "测试标题": "测试配置文件不存在",
                "前置条件": "配置文件不存在",
                "操作步骤": "1. 调用配置加载函数，传入不存在的文件路径\n2. 验证异常处理",
                "预期结果": "函数抛出FileNotFoundError异常",
                "优先级": "中",
                "实际结果": ""
            },
            {
                "用例ID": "TC_CONFIG_003",
                "测试标题": "测试配置文件格式错误",
                "前置条件": "配置文件存在但格式错误",
                "操作步骤": "1. 调用配置加载函数，传入格式错误的配置文件\n2. 验证异常处理",
                "预期结果": "函数抛出解析异常",
                "优先级": "中",
                "实际结果": ""
            },
            {
                "用例ID": "TC_CONFIG_004",
                "测试标题": "测试多环境配置切换",
                "前置条件": "配置文件包含多个环境配置",
                "操作步骤": "1. 调用配置加载函数，分别传入不同的环境参数\n2. 验证返回的配置对象",
                "预期结果": "成功切换不同环境的配置，返回正确的配置对象",
                "优先级": "高",
                "实际结果": ""
            }
        ],
        "日志管理": [
            {
                "用例ID": "TC_LOG_001",
                "测试标题": "测试日志功能",
                "前置条件": "日志配置正确",
                "操作步骤": "1. 获取日志记录器\n2. 写入不同级别的日志\n3. 验证日志输出",
                "预期结果": "日志写入成功，控制台和文件中都有正确的日志输出",
                "优先级": "高",
                "实际结果": ""
            },
            {
                "用例ID": "TC_LOG_002",
                "测试标题": "测试日志记录器创建",
                "前置条件": "无",
                "操作步骤": "1. 创建多个不同名称的日志记录器\n2. 验证日志记录器创建成功",
                "预期结果": "成功创建多个日志记录器，每个记录器都能正常工作",
                "优先级": "中",
                "实际结果": ""
            }
        ],
        "数据库操作": [
            {
                "用例ID": "TC_DB_001",
                "测试标题": "测试数据库连接",
                "前置条件": "数据库配置正确",
                "操作步骤": "1. 调用数据库连接函数\n2. 验证连接成功",
                "预期结果": "数据库连接成功，返回有效的数据库连接对象",
                "优先级": "高",
                "实际结果": ""
            },
            {
                "用例ID": "TC_DB_002",
                "测试标题": "测试数据表创建",
                "前置条件": "数据库连接成功",
                "操作步骤": "1. 定义表结构\n2. 调用创建表函数\n3. 验证表创建成功",
                "预期结果": "数据表创建成功，可通过查询验证",
                "优先级": "高",
                "实际结果": ""
            },
            {
                "用例ID": "TC_DB_003",
                "测试标题": "测试数据插入",
                "前置条件": "数据表已创建",
                "操作步骤": "1. 准备测试数据\n2. 调用插入数据函数\n3. 查询验证数据插入成功",
                "预期结果": "数据插入成功，返回正确的插入ID，查询能获取到插入的数据",
                "优先级": "高",
                "实际结果": ""
            },
            {
                "用例ID": "TC_DB_004",
                "测试标题": "测试数据更新",
                "前置条件": "数据表中存在测试数据",
                "操作步骤": "1. 准备更新数据\n2. 调用更新数据函数\n3. 查询验证数据更新成功",
                "预期结果": "数据更新成功，返回影响行数为1，查询能获取到更新后的数据",
                "优先级": "高",
                "实际结果": ""
            },
            {
                "用例ID": "TC_DB_005",
                "测试标题": "测试数据删除",
                "前置条件": "数据表中存在测试数据",
                "操作步骤": "1. 准备删除条件\n2. 调用删除数据函数\n3. 查询验证数据删除成功",
                "预期结果": "数据删除成功，返回影响行数为1，查询不到被删除的数据",
                "优先级": "高",
                "实际结果": ""
            },
            {
                "用例ID": "TC_DB_006",
                "测试标题": "测试插入重复数据",
                "前置条件": "数据表已创建，包含唯一约束",
                "操作步骤": "1. 插入一条数据\n2. 再次插入相同唯一字段的数据\n3. 验证异常处理",
                "预期结果": "第二次插入失败，抛出唯一性约束异常",
                "优先级": "中",
                "实际结果": ""
            }
        ],
        "自动化库": [
            {
                "用例ID": "TC_AUTO_001",
                "测试标题": "测试自动化库初始化",
                "前置条件": "自动化库配置正确",
                "操作步骤": "1. 初始化自动化库实例\n2. 验证实例创建成功",
                "预期结果": "自动化库实例创建成功，返回有效的驱动对象",
                "优先级": "高",
                "实际结果": ""
            },
            {
                "用例ID": "TC_AUTO_002",
                "测试标题": "测试无效的自动化库类型",
                "前置条件": "无",
                "操作步骤": "1. 传入无效的自动化库类型\n2. 验证异常处理",
                "预期结果": "函数抛出ValueError异常",
                "优先级": "中",
                "实际结果": ""
            },
            {
                "用例ID": "TC_AUTO_003",
                "测试标题": "测试自动化库with语句支持",
                "前置条件": "自动化库配置正确",
                "操作步骤": "1. 使用with语句初始化自动化库\n2. 执行简单操作\n3. 验证资源释放",
                "预期结果": "自动化库正确初始化，操作执行成功，with语句结束后资源正确释放",
                "优先级": "中",
                "实际结果": ""
            },
            {
                "用例ID": "TC_AUTO_004",
                "测试标题": "测试Web自动化库统一接口",
                "前置条件": "Web自动化库配置正确",
                "操作步骤": "1. 初始化Web自动化库\n2. 验证核心方法存在\n3. 验证方法调用成功",
                "预期结果": "Web自动化库具有统一的核心方法，方法调用成功",
                "优先级": "高",
                "实际结果": ""
            }
        ]
    }
    
    # 创建表头样式
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
    header_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    
    # 创建数据样式
    data_alignment = Alignment(vertical="top", wrap_text=True)
    
    # 遍历测试模块，创建工作表
    for module, testcases in testcase_data.items():
        # 创建工作表
        ws = wb.create_sheet(title=module)
        
        # 定义表头
        headers = ["用例ID", "测试模块", "测试标题", "前置条件", "操作步骤", "预期结果", "优先级", "实际结果"]
        
        # 写入表头
        ws.append(headers)
        
        # 设置表头样式
        for col in range(1, len(headers) + 1):
            cell = ws.cell(row=1, column=col)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_alignment
        
        # 写入测试用例数据
        for testcase in testcases:
            row = [
                testcase["用例ID"],
                module,
                testcase["测试标题"],
                testcase["前置条件"],
                testcase["操作步骤"],
                testcase["预期结果"],
                testcase["优先级"],
                testcase["实际结果"]
            ]
            ws.append(row)
        
        # 设置数据样式和列宽
        for row in range(2, ws.max_row + 1):
            for col in range(1, len(headers) + 1):
                cell = ws.cell(row=row, column=col)
                cell.alignment = data_alignment
        
        # 设置列宽
        column_widths = [12, 15, 30, 25, 40, 30, 10, 20]
        for col, width in enumerate(column_widths, 1):
            ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = width
    
    # 保存工作簿
    excel_file_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "test_cases.xlsx")
    wb.save(excel_file_path)
    
    logger.info(f"成功创建Excel测试用例文件: {excel_file_path}")
    return excel_file_path


if __name__ == "__main__":
    create_excel_testcases()
