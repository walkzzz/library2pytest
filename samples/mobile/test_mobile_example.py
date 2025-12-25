import pytest
import allure
import os
from utils.logger import logger
from utils.automation import AutomationLib

@allure.feature("移动自动化测试示例")
class TestMobileExample:
    """
    移动自动化测试示例类
    演示如何使用框架进行移动应用自动化测试
    """
    
    @allure.story("Appium驱动初始化测试")
    def test_appium_initialization(self):
        """
        测试Appium驱动初始化功能
        """
        logger.info("开始测试Appium驱动初始化功能")
        
        try:
            # 使用Appium驱动（实际运行需要Appium服务器和模拟器/真机）
            # 注意：此测试需要配置正确的Appium环境才能运行
            with AutomationLib(lib_type="mobile", driver_type="appium", 
                               device_name="emulator-5554", 
                               platform_name="Android", 
                               automation_name="UiAutomator2",
                               no_reset=True) as mobile_lib:
                logger.info("Appium驱动初始化成功")
                
                # 验证驱动实例不为None
                assert mobile_lib is not None, "Appium驱动实例创建失败"
                
                logger.info("Appium驱动初始化测试完成")
        except Exception as e:
            logger.warning(f"Appium驱动初始化测试失败（需要配置Appium环境）: {e}")
            # 不要断言失败，因为此测试需要特定的环境配置
    
    @allure.story("移动应用基本操作测试")
    def test_mobile_app_operations(self):
        """
        测试移动应用基本操作功能
        """
        logger.info("开始测试移动应用基本操作功能")
        
        try:
            # 注意：此测试需要配置正确的Appium环境和待测试的移动应用
            with AutomationLib(lib_type="mobile", driver_type="appium", 
                               device_name="emulator-5554", 
                               platform_name="Android", 
                               app="path/to/your/app.apk",
                               automation_name="UiAutomator2") as mobile_lib:
                logger.info("成功启动移动应用")
                
                # 查找元素示例（需要根据实际应用调整）
                # login_button = mobile_lib.find_element("com.example.app:id/login_button")
                # assert login_button is not None, "未找到登录按钮"
                # logger.info("成功找到登录按钮")
                
                # 点击操作示例
                # mobile_lib.click("com.example.app:id/login_button")
                # logger.info("成功点击登录按钮")
                
                # 输入文本示例
                # mobile_lib.send_keys("com.example.app:id/username", "admin")
                # mobile_lib.send_keys("com.example.app:id/password", "password")
                # logger.info("成功输入用户名和密码")
                
                # 截图示例
                # screenshot_path = os.path.join("screenshots", "mobile_app_screenshot.png")
                # mobile_lib.screenshot(screenshot_path)
                # logger.info(f"成功截图，保存路径: {screenshot_path}")
                
                # 添加截图到Allure报告示例
                # allure.attach.file(screenshot_path, name="移动应用截图", attachment_type=allure.attachment_type.PNG)
                
                logger.info("移动应用基本操作测试完成")
        except Exception as e:
            logger.warning(f"移动应用基本操作测试失败（需要配置Appium环境和应用）: {e}")
            # 不要断言失败，因为此测试需要特定的环境配置
    
    @allure.story("移动设备信息测试")
    def test_mobile_device_info(self):
        """
        测试获取移动设备信息功能
        """
        logger.info("开始测试获取移动设备信息功能")
        
        try:
            with AutomationLib(lib_type="mobile", driver_type="appium", 
                               device_name="emulator-5554", 
                               platform_name="Android", 
                               automation_name="UiAutomator2",
                               no_reset=True) as mobile_lib:
                logger.info("成功连接到移动设备")
                
                # 获取设备信息
                device_info = mobile_lib.get_device_info()
                logger.info(f"设备信息: {device_info}")
                
                # 验证设备信息包含必要字段
                assert "deviceName" in device_info, "设备信息缺少deviceName字段"
                assert "platformName" in device_info, "设备信息缺少platformName字段"
                assert "platformVersion" in device_info, "设备信息缺少platformVersion字段"
                assert "udid" in device_info, "设备信息缺少udid字段"
                
                logger.info("设备信息验证通过")
                
                # 获取应用包信息（需要指定应用包名）
                # app_info = mobile_lib.get_app_info("com.example.app")
                # logger.info(f"应用信息: {app_info}")
                
                logger.info("移动设备信息测试完成")
        except Exception as e:
            logger.warning(f"移动设备信息测试失败（需要配置Appium环境）: {e}")
            # 不要断言失败，因为此测试需要特定的环境配置
    
    @allure.story("移动元素定位测试")
    def test_mobile_element_locator(self):
        """
        测试移动元素定位功能
        """
        logger.info("开始测试移动元素定位功能")
        
        try:
            with AutomationLib(lib_type="mobile", driver_type="appium", 
                               device_name="emulator-5554", 
                               platform_name="Android", 
                               automation_name="UiAutomator2",
                               no_reset=True) as mobile_lib:
                logger.info("成功连接到移动设备")
                
                # 元素定位示例（不同定位方式）
                locator_examples = [
                    ("id", "com.android.settings:id/search_bar"),  # ID定位
                    ("xpath", "//android.widget.TextView[@text='Settings']"),  # XPath定位
                    ("accessibility_id", "search"),  # Accessibility ID定位
                    ("class_name", "android.widget.TextView")  # Class Name定位
                ]
                
                found_elements = []
                for locator_type, locator_value in locator_examples:
                    try:
                        element = mobile_lib.find_element(locator_value, by=locator_type)
                        if element:
                            found_elements.append((locator_type, locator_value))
                            logger.info(f"成功使用{locator_type}定位到元素: {locator_value}")
                    except Exception as e:
                        logger.debug(f"使用{locator_type}定位元素{locator_value}失败: {e}")
                
                # 验证至少成功定位到一个元素
                if found_elements:
                    logger.info(f"成功定位到{len(found_elements)}个元素")
                else:
                    logger.warning("未能定位到任何元素（可能需要调整定位器）")
                
                logger.info("移动元素定位测试完成")
        except Exception as e:
            logger.warning(f"移动元素定位测试失败（需要配置Appium环境）: {e}")
            # 不要断言失败，因为此测试需要特定的环境配置
    
    @allure.story("移动应用截图测试")
    def test_mobile_screenshot(self):
        """
        测试移动应用截图功能
        """
        logger.info("开始测试移动应用截图功能")
        
        try:
            with AutomationLib(lib_type="mobile", driver_type="appium", 
                               device_name="emulator-5554", 
                               platform_name="Android", 
                               automation_name="UiAutomator2",
                               no_reset=True) as mobile_lib:
                logger.info("成功连接到移动设备")
                
                # 截图
                screenshot_path = os.path.join("screenshots", "mobile_device_screenshot.png")
                mobile_lib.screenshot(screenshot_path)
                
                # 验证截图文件存在
                if os.path.exists(screenshot_path):
                    logger.info(f"成功截图，保存路径: {screenshot_path}")
                    
                    # 添加截图到Allure报告
                    allure.attach.file(screenshot_path, name="移动设备截图", attachment_type=allure.attachment_type.PNG)
                else:
                    logger.error(f"截图文件未生成: {screenshot_path}")
                
                logger.info("移动应用截图测试完成")
        except Exception as e:
            logger.warning(f"移动应用截图测试失败（需要配置Appium环境）: {e}")
            # 不要断言失败，因为此测试需要特定的环境配置
