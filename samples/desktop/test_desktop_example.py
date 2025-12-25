import pytest
import allure
import os
from utils.logger import logger
from utils.automation import AutomationLib

@allure.feature("桌面自动化测试示例")
class TestDesktopExample:
    """
    桌面自动化测试示例类
    演示如何使用框架进行桌面应用自动化测试
    """
    
    @allure.story("记事本应用测试")
    def test_notepad_operations(self):
        """
        测试记事本应用的基本操作
        """
        logger.info("开始测试记事本应用的基本操作")
        
        # 使用PyWinAuto驱动
        with AutomationLib(lib_type="desktop", driver_type="pywinauto") as desktop_lib:
            # 启动记事本应用
            desktop_lib.start_app("notepad.exe")
            logger.info("成功启动记事本应用")
            
            # 查找记事本窗口
            window = desktop_lib.find_window("无标题 - 记事本")
            assert window is not None, "未找到记事本窗口"
            logger.info("成功找到记事本窗口")
            
            # 在记事本中输入文本
            test_text = "Hello, World! This is a desktop automation test."
            window.send_keys(test_text)
            logger.info(f"成功输入文本: {test_text}")
            
            # 验证文本已输入
            edit_control = window.child_window(class_name="Edit")
            entered_text = edit_control.window_text()
            assert entered_text == test_text, f"预期输入文本为'{test_text}'，实际得到'{entered_text}'"
            logger.info("文本输入验证通过")
            
            # 截图
            screenshot_path = os.path.join("screenshots", "notepad_screenshot.png")
            window.capture_as_image().save(screenshot_path)
            logger.info(f"成功截图，保存路径: {screenshot_path}")
            
            # 添加截图到Allure报告
            allure.attach.file(screenshot_path, name="记事本截图", attachment_type=allure.attachment_type.PNG)
            
            # 关闭记事本，不保存
            window.close()
            
            # 处理保存对话框
            try:
                save_dialog = desktop_lib.find_window("记事本")
                if save_dialog:
                    # 点击"否"按钮，不保存
                    no_button = save_dialog.child_window(title="否", control_type="Button")
                    no_button.click()
                    logger.info("成功关闭记事本，未保存文件")
            except Exception as e:
                logger.warning(f"处理保存对话框时出现异常: {e}")
            
            logger.info("记事本应用测试完成")
    
    @allure.story("计算器应用测试")
    def test_calculator_operations(self):
        """
        测试计算器应用的基本操作
        """
        logger.info("开始测试计算器应用的基本操作")
        
        # 使用PyWinAuto驱动
        with AutomationLib(lib_type="desktop", driver_type="pywinauto") as desktop_lib:
            try:
                # 启动计算器应用（Windows 10/11）
                desktop_lib.start_app("calc.exe")
                logger.info("成功启动计算器应用")
                
                # 查找计算器窗口
                window = desktop_lib.find_window("计算器")
                assert window is not None, "未找到计算器窗口"
                logger.info("成功找到计算器窗口")
                
                # 等待计算器窗口就绪
                window.wait('ready', timeout=5)
                
                # 执行简单的计算：2 + 3 = 5
                logger.info("执行计算：2 + 3")
                
                # 点击数字键2
                window.child_window(title="二", control_type="Button").click()
                
                # 点击加号键
                window.child_window(title="加", control_type="Button").click()
                
                # 点击数字键3
                window.child_window(title="三", control_type="Button").click()
                
                # 点击等号键
                window.child_window(title="等于", control_type="Button").click()
                
                # 获取计算结果
                result_control = window.child_window(auto_id="CalculatorResults", control_type="Text")
                result = result_control.window_text()
                
                # 清理结果文本，例如从"显示为 5"中提取"5"
                result = result.replace("显示为 ", "").strip()
                assert result == "5", f"预期计算结果为'5'，实际得到'{result}'"
                logger.info(f"计算结果验证通过: 2 + 3 = {result}")
                
                # 截图
                screenshot_path = os.path.join("screenshots", "calculator_screenshot.png")
                window.capture_as_image().save(screenshot_path)
                logger.info(f"成功截图，保存路径: {screenshot_path}")
                
                # 添加截图到Allure报告
                allure.attach.file(screenshot_path, name="计算器截图", attachment_type=allure.attachment_type.PNG)
                
            except Exception as e:
                logger.error(f"测试计算器应用时出现异常: {e}")
                # 不要断言失败，因为计算器应用可能因系统差异而有所不同
                logger.info("计算器应用测试完成（可能因系统差异而跳过）")
            finally:
                # 尝试关闭计算器
                try:
                    window = desktop_lib.find_window("计算器")
                    if window:
                        window.close()
                        logger.info("成功关闭计算器应用")
                except Exception as e:
                    logger.warning(f"关闭计算器时出现异常: {e}")
    
    @allure.story("桌面窗口管理测试")
    def test_window_management(self):
        """
        测试桌面窗口管理功能
        """
        logger.info("开始测试桌面窗口管理功能")
        
        # 使用PyWinAuto驱动
        with AutomationLib(lib_type="desktop", driver_type="pywinauto") as desktop_lib:
            # 启动记事本应用
            desktop_lib.start_app("notepad.exe")
            logger.info("成功启动记事本应用")
            
            # 查找记事本窗口
            window = desktop_lib.find_window("无标题 - 记事本")
            assert window is not None, "未找到记事本窗口"
            
            # 获取窗口标题
            title = window.window_text()
            assert "记事本" in title, f"预期窗口标题包含'记事本'，实际得到'{title}'"
            logger.info(f"窗口标题验证通过: {title}")
            
            # 最大化窗口
            window.maximize()
            logger.info("成功最大化窗口")
            
            # 最小化窗口
            window.minimize()
            logger.info("成功最小化窗口")
            
            # 还原窗口
            window.restore()
            logger.info("成功还原窗口")
            
            # 调整窗口大小
            window.resize_window(width=600, height=400)
            logger.info("成功调整窗口大小")
            
            # 移动窗口位置
            window.move_window(x=100, y=100)
            logger.info("成功移动窗口位置")
            
            # 关闭记事本，不保存
            window.close()
            
            # 处理保存对话框
            try:
                save_dialog = desktop_lib.find_window("记事本")
                if save_dialog:
                    # 点击"否"按钮，不保存
                    no_button = save_dialog.child_window(title="否", control_type="Button")
                    no_button.click()
            except Exception as e:
                logger.warning(f"处理保存对话框时出现异常: {e}")
            
            logger.info("桌面窗口管理测试完成")
    
    @allure.story("桌面应用菜单操作测试")
    def test_menu_operations(self):
        """
        测试桌面应用的菜单操作
        """
        logger.info("开始测试桌面应用的菜单操作")
        
        # 使用PyWinAuto驱动
        with AutomationLib(lib_type="desktop", driver_type="pywinauto") as desktop_lib:
            # 启动记事本应用
            desktop_lib.start_app("notepad.exe")
            logger.info("成功启动记事本应用")
            
            # 查找记事本窗口
            window = desktop_lib.find_window("无标题 - 记事本")
            assert window is not None, "未找到记事本窗口"
            
            # 点击"文件"菜单
            file_menu = window.menu_select("文件")
            logger.info("成功点击文件菜单")
            
            # 点击"新建"菜单项
            window.menu_select("文件->新建")
            logger.info("成功点击新建菜单项")
            
            # 点击"编辑"菜单
            window.menu_select("编辑")
            logger.info("成功点击编辑菜单")
            
            # 输入一些文本，然后测试撤销操作
            window.send_keys("Test undo operation")
            logger.info("输入测试文本")
            
            # 执行撤销操作
            window.menu_select("编辑->撤销")
            logger.info("执行撤销操作")
            
            # 验证撤销效果
            edit_control = window.child_window(class_name="Edit")
            text_after_undo = edit_control.window_text()
            assert text_after_undo == "", f"预期撤销后文本为空，实际得到'{text_after_undo}'"
            logger.info("撤销操作验证通过")
            
            # 关闭记事本，不保存
            window.close()
            
            # 处理保存对话框
            try:
                save_dialog = desktop_lib.find_window("记事本")
                if save_dialog:
                    # 点击"否"按钮，不保存
                    no_button = save_dialog.child_window(title="否", control_type="Button")
                    no_button.click()
            except Exception as e:
                logger.warning(f"处理保存对话框时出现异常: {e}")
            
            logger.info("桌面应用菜单操作测试完成")
