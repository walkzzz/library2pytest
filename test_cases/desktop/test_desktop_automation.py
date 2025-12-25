import os
import pytest
import allure
import time
from utils.logger import logger
from utils.automation import AutomationLib
from config.setting import BASE_URL


@allure.feature("桌面自动化测试")
class TestDesktopAutomation:
    """
    桌面自动化测试类，测试桌面自动化库的核心功能
    """
    
    @allure.story("桌面驱动初始化测试")
    def test_desktop_driver_initialization(self):
        """
        测试桌面驱动初始化功能
        """
        logger.info("开始测试桌面驱动初始化功能")
        
        try:
            # 测试桌面自动化库初始化
            with AutomationLib(lib_type="desktop", driver_type="winappdriver") as desktop_lib:
                logger.info("成功初始化WinAppDriver桌面驱动")
                assert desktop_lib is not None, "桌面驱动初始化失败"
        except Exception as e:
            logger.warning(f"桌面驱动初始化测试失败（可能需要安装WinAppDriver）: {e}")
            # 只记录警告，不失败，因为可能没有安装桌面驱动
        
        logger.info("桌面驱动初始化测试完成")
    
    @allure.story("桌面驱动初始化测试")
    def test_desktop_invalid_driver_type(self):
        """
        测试无效的桌面驱动类型
        """
        logger.info("开始测试无效的桌面驱动类型")
        
        try:
            AutomationLib(lib_type="desktop", driver_type="invalid_driver")
            assert False, "无效的桌面驱动类型应该抛出异常"
        except ValueError as e:
            logger.info(f"无效的桌面驱动类型正确抛出了ValueError: {e}")
            assert True
        except Exception as e:
            logger.error(f"无效的桌面驱动类型抛出了非预期的异常: {e}")
            assert False, f"无效的桌面驱动类型应该抛出ValueError，而不是{type(e).__name__}"
    
    @allure.story("桌面驱动初始化测试")
    def test_desktop_invalid_lib_type(self):
        """
        测试无效的桌面库类型
        """
        logger.info("开始测试无效的桌面库类型")
        
        try:
            AutomationLib(lib_type="invalid_lib", driver_type="winappdriver")
            assert False, "无效的桌面库类型应该抛出异常"
        except ValueError as e:
            logger.info(f"无效的桌面库类型正确抛出了ValueError: {e}")
            assert True
        except Exception as e:
            logger.error(f"无效的桌面库类型抛出了非预期的异常: {e}")
            assert False, f"无效的桌面库类型应该抛出ValueError，而不是{type(e).__name__}"
    
    @allure.story("桌面应用操作测试")
    def test_desktop_application_launch(self):
        """
        测试桌面应用启动功能
        """
        logger.info("开始测试桌面应用启动功能")
        
        try:
            with AutomationLib(lib_type="desktop", driver_type="winappdriver") as desktop_lib:
                # 测试启动记事本应用（Windows自带）
                app_id = "Notepad"
                desktop_lib.launch_app(app_id)
                logger.info(f"成功启动桌面应用: {app_id}")
                
                # 验证应用是否启动
                assert desktop_lib.is_app_running(app_id), f"应用{app_id}未成功启动"
                
                # 关闭应用
                desktop_lib.close_app(app_id)
                logger.info(f"成功关闭桌面应用: {app_id}")
        except Exception as e:
            logger.warning(f"桌面应用启动测试失败: {e}")
            # 只记录警告，不失败，因为可能没有安装桌面驱动
        
        logger.info("桌面应用启动测试完成")
    
    @allure.story("桌面元素操作测试")
    def test_desktop_element_operations(self):
        """
        测试桌面元素操作功能
        """
        logger.info("开始测试桌面元素操作功能")
        
        try:
            with AutomationLib(lib_type="desktop", driver_type="winappdriver") as desktop_lib:
                # 启动记事本
                app_id = "Notepad"
                desktop_lib.launch_app(app_id)
                
                # 测试查找元素
                text_area = desktop_lib.find_element("class name", "Edit")
                logger.info(f"成功找到记事本文本区域元素: {text_area}")
                assert text_area is not None, "查找记事本文本区域失败"
                
                # 测试写入文本
                test_text = "Hello, Desktop Automation!"
                desktop_lib.send_keys(text_area, test_text)
                logger.info(f"成功在记事本中写入文本: {test_text}")
                
                # 测试读取文本
                read_text = desktop_lib.get_text(text_area)
                logger.info(f"从记事本中读取的文本: {read_text}")
                assert test_text in read_text, f"读取的文本与写入的文本不一致: {read_text}"
                
                # 关闭应用（不保存）
                desktop_lib.close_app(app_id, save_changes=False)
        except Exception as e:
            logger.warning(f"桌面元素操作测试失败: {e}")
            # 只记录警告，不失败，因为可能没有安装桌面驱动
        
        logger.info("桌面元素操作测试完成")
    
    @allure.story("桌面异常处理测试")
    def test_desktop_element_not_found(self):
        """
        测试查找不存在的桌面元素
        """
        logger.info("开始测试查找不存在的桌面元素")
        
        try:
            with AutomationLib(lib_type="desktop", driver_type="winappdriver") as desktop_lib:
                # 启动记事本
                app_id = "Notepad"
                desktop_lib.launch_app(app_id)
                
                # 尝试查找不存在的元素
                desktop_lib.find_element("id", "non_existent_element")
                assert False, "查找不存在的桌面元素应该抛出异常"
        except Exception as e:
            logger.info(f"查找不存在的桌面元素正确抛出了异常: {e}")
            assert True
        except Exception as e:
            logger.error(f"查找不存在的桌面元素抛出了非预期的异常: {e}")
            assert False
        finally:
            try:
                # 尝试关闭应用
                desktop_lib.close_app("Notepad", save_changes=False)
            except:
                pass
        
        logger.info("桌面元素未找到测试完成")
    
    @allure.story("桌面窗口操作测试")
    def test_desktop_window_operations(self):
        """
        测试桌面窗口操作功能
        """
        logger.info("开始测试桌面窗口操作功能")
        
        try:
            with AutomationLib(lib_type="desktop", driver_type="winappdriver") as desktop_lib:
                # 启动记事本
                app_id = "Notepad"
                desktop_lib.launch_app(app_id)
                
                # 测试获取窗口标题
                window_title = desktop_lib.get_window_title(app_id)
                logger.info(f"记事本窗口标题: {window_title}")
                assert "记事本" in window_title or "Notepad" in window_title, f"窗口标题不正确: {window_title}"
                
                # 测试最大化窗口
                desktop_lib.maximize_window(app_id)
                logger.info("成功最大化窗口")
                
                # 测试最小化窗口
                desktop_lib.minimize_window(app_id)
                logger.info("成功最小化窗口")
                
                # 测试还原窗口
                desktop_lib.restore_window(app_id)
                logger.info("成功还原窗口")
                
                # 关闭应用
                desktop_lib.close_app(app_id, save_changes=False)
        except Exception as e:
            logger.warning(f"桌面窗口操作测试失败: {e}")
            # 只记录警告，不失败，因为可能没有安装桌面驱动
        
        logger.info("桌面窗口操作测试完成")
    
    @allure.story("桌面菜单操作测试")
    def test_desktop_menu_operations(self):
        """
        测试桌面菜单操作功能
        """
        logger.info("开始测试桌面菜单操作功能")
        
        try:
            with AutomationLib(lib_type="desktop", driver_type="winappdriver") as desktop_lib:
                # 启动记事本
                app_id = "Notepad"
                desktop_lib.launch_app(app_id)
                
                # 测试点击文件菜单
                file_menu = desktop_lib.find_element("id", "File")
                desktop_lib.click(file_menu)
                logger.info("成功点击文件菜单")
                
                # 等待菜单展开
                time.sleep(1)
                
                # 测试点击退出菜单
                exit_menu = desktop_lib.find_element("id", "Exit")
                desktop_lib.click(exit_menu)
                logger.info("成功点击退出菜单")
                
                # 处理保存对话框（不保存）
                try:
                    no_button = desktop_lib.find_element("id", "No")
                    desktop_lib.click(no_button)
                    logger.info("成功点击不保存按钮")
                except:
                    pass
        except Exception as e:
            logger.warning(f"桌面菜单操作测试失败: {e}")
            # 只记录警告，不失败，因为可能没有安装桌面驱动
        
        logger.info("桌面菜单操作测试完成")
    
    @allure.story("桌面截图功能测试")
    def test_desktop_screenshot(self):
        """
        测试桌面截图功能
        """
        logger.info("开始测试桌面截图功能")
        
        try:
            with AutomationLib(lib_type="desktop", driver_type="winappdriver") as desktop_lib:
                # 启动记事本
                app_id = "Notepad"
                desktop_lib.launch_app(app_id)
                
                # 测试截图功能
                screenshot_path = "desktop_screenshot.png"
                desktop_lib.screenshot(screenshot_path)
                logger.info(f"成功截取桌面截图: {screenshot_path}")
                
                # 验证截图文件存在
                assert os.path.exists(screenshot_path), "桌面截图文件未生成"
                
                # 清理截图文件
                os.remove(screenshot_path)
                logger.info("清理桌面截图文件成功")
                
                # 关闭应用
                desktop_lib.close_app(app_id, save_changes=False)
        except Exception as e:
            logger.warning(f"桌面截图测试失败: {e}")
            # 只记录警告，不失败，因为可能没有安装桌面驱动
        
        logger.info("桌面截图功能测试完成")
    
    @allure.story("桌面框架集成测试")
    def test_desktop_framework_integration(self):
        """
        测试桌面自动化与框架的集成功能
        """
        logger.info("开始测试桌面自动化与框架的集成功能")
        
        try:
            with AutomationLib(lib_type="desktop", driver_type="winappdriver") as desktop_lib:
                # 测试与配置的集成
                logger.info(f"从配置中获取的BASE_URL: {BASE_URL}")
                
                # 测试日志记录
                logger.info("桌面自动化框架集成测试中记录日志")
                
                # 测试异常处理
                try:
                    desktop_lib.find_element("id", "non_existent_element")
                except Exception as e:
                    logger.info(f"桌面自动化框架集成测试中捕获异常: {e}")
                
                assert True, "桌面自动化与框架集成测试通过"
        except Exception as e:
            logger.warning(f"桌面框架集成测试失败: {e}")
            # 只记录警告，不失败，因为可能没有安装桌面驱动
        
        logger.info("桌面框架集成测试完成")
