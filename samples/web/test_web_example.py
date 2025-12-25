import pytest
import allure
import os
from utils.logger import logger
from utils.automation import AutomationLib

@allure.feature("Web自动化测试示例")
class TestWebExample:
    """
    Web自动化测试示例类
    演示如何使用框架进行Web自动化测试
    """
    
    @allure.story("浏览器初始化测试")
    def test_browser_initialization(self):
        """
        测试浏览器初始化功能
        """
        logger.info("开始测试浏览器初始化功能")
        
        # 使用Selenium WebDriver初始化浏览器
        with AutomationLib(lib_type="web", driver_type="selenium", browser="chrome", headless=True) as web_lib:
            logger.info("浏览器初始化成功")
            
            # 验证浏览器实例不为None
            assert web_lib is not None, "浏览器实例创建失败"
            
            logger.info("浏览器初始化测试完成")
    
    @allure.story("页面导航测试")
    def test_page_navigation(self):
        """
        测试页面导航功能
        """
        logger.info("开始测试页面导航功能")
        
        # 使用Playwright WebDriver
        with AutomationLib(lib_type="web", driver_type="playwright", browser="chromium", headless=True) as web_lib:
            # 打开示例网站
            web_lib.get("https://www.example.com")
            logger.info("成功打开示例网站")
            
            # 验证页面标题
            title = web_lib.get_title()
            assert "Example Domain" in title, f"预期页面标题包含'Example Domain'，实际得到'{title}'"
            logger.info(f"页面标题验证通过: {title}")
            
            # 验证页面URL
            url = web_lib.get_current_url()
            assert "example.com" in url, f"预期页面URL包含'example.com'，实际得到'{url}'"
            logger.info(f"页面URL验证通过: {url}")
            
            logger.info("页面导航测试完成")
    
    @allure.story("元素定位和操作测试")
    def test_element_operations(self):
        """
        测试元素定位和操作功能
        """
        logger.info("开始测试元素定位和操作功能")
        
        with AutomationLib(lib_type="web", driver_type="selenium", browser="chrome", headless=True) as web_lib:
            # 打开示例网站
            web_lib.get("https://www.example.com")
            
            # 查找元素
            heading = web_lib.find_element("h1")
            assert heading is not None, "未找到h1元素"
            logger.info("成功定位h1元素")
            
            # 获取元素文本
            heading_text = web_lib.get_text("h1")
            assert "Example Domain" in heading_text, f"预期h1文本包含'Example Domain'，实际得到'{heading_text}'"
            logger.info(f"h1元素文本验证通过: {heading_text}")
            
            # 查找链接元素
            link = web_lib.find_element("a")
            assert link is not None, "未找到链接元素"
            logger.info("成功定位链接元素")
            
            # 获取链接属性
            link_href = web_lib.get_attribute("a", "href")
            assert "iana.org" in link_href, f"预期链接包含'iana.org'，实际得到'{link_href}'"
            logger.info(f"链接属性验证通过: {link_href}")
            
            logger.info("元素定位和操作测试完成")
    
    @allure.story("截图功能测试")
    def test_screenshot(self):
        """
        测试截图功能
        """
        logger.info("开始测试截图功能")
        
        # 确保截图目录存在
        screenshot_dir = "screenshots"
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)
        
        with AutomationLib(lib_type="web", driver_type="playwright", browser="chromium", headless=True) as web_lib:
            # 打开示例网站
            web_lib.get("https://www.example.com")
            
            # 截图
            screenshot_path = os.path.join(screenshot_dir, "example_screenshot.png")
            web_lib.screenshot(screenshot_path)
            
            # 验证截图文件存在
            assert os.path.exists(screenshot_path), f"截图文件未生成: {screenshot_path}"
            logger.info(f"截图功能测试完成，截图保存路径: {screenshot_path}")
            
            # 添加截图到Allure报告
            allure.attach.file(screenshot_path, name="示例网站截图", attachment_type=allure.attachment_type.PNG)
    
    @allure.story("JavaScript执行测试")
    def test_javascript_execution(self):
        """
        测试JavaScript执行功能
        """
        logger.info("开始测试JavaScript执行功能")
        
        with AutomationLib(lib_type="web", driver_type="selenium", browser="chrome", headless=True) as web_lib:
            # 打开示例网站
            web_lib.get("https://www.example.com")
            
            # 执行JavaScript代码
            result = web_lib.execute_script("return document.title;")
            logger.info(f"JavaScript执行结果: {result}")
            
            # 验证结果
            assert "Example Domain" in result, f"预期JavaScript执行结果包含'Example Domain'，实际得到'{result}'"
            
            # 执行修改页面的JavaScript
            web_lib.execute_script("document.querySelector('h1').textContent = 'Modified Title';")
            
            # 验证页面已修改
            modified_text = web_lib.get_text("h1")
            assert modified_text == "Modified Title", f"预期h1文本已修改为'Modified Title'，实际得到'{modified_text}'"
            logger.info(f"JavaScript修改页面测试通过")
            
            logger.info("JavaScript执行测试完成")
    
    @allure.story("浏览器窗口管理测试")
    def test_window_management(self):
        """
        测试浏览器窗口管理功能
        """
        logger.info("开始测试浏览器窗口管理功能")
        
        with AutomationLib(lib_type="web", driver_type="playwright", browser="chromium", headless=True) as web_lib:
            # 打开示例网站
            web_lib.get("https://www.example.com")
            
            # 获取当前窗口句柄
            original_window = web_lib.get_current_window_handle()
            logger.info(f"当前窗口句柄: {original_window}")
            
            # 打开新标签页
            web_lib.execute_script("window.open('https://www.example.org', '_blank');")
            logger.info("成功打开新标签页")
            
            # 获取所有窗口句柄
            windows = web_lib.get_window_handles()
            assert len(windows) >= 2, f"预期至少有2个窗口，实际得到{len(windows)}个"
            logger.info(f"窗口数量验证通过: {len(windows)}个窗口")
            
            # 切换到新窗口
            for window in windows:
                if window != original_window:
                    web_lib.switch_to_window(window)
                    break
            
            # 验证已切换到新窗口
            new_url = web_lib.get_current_url()
            assert "example.org" in new_url, f"预期已切换到example.org，实际在{new_url}"
            logger.info(f"窗口切换验证通过: {new_url}")
            
            logger.info("浏览器窗口管理测试完成")
