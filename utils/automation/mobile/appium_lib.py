from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config.setting import APPIUM_CONFIG
from utils.logger import logger
import os
from config.setting import SCREENSHOT_DIR


class AppiumLib:
    """
    Appium自动化库封装
    用于移动应用自动化测试（Android和iOS）
    """
    
    def __init__(self, platform=None, device_name=None, app=None):
        """
        初始化Appium驱动
        :param platform: 平台类型，可选值：Android, iOS
        :param device_name: 设备名称
        :param app: 应用路径或包名
        """
        self.driver = None
        self.logger = logger
        self.platform = platform or APPIUM_CONFIG.get('platform', 'Android')
        self.device_name = device_name or APPIUM_CONFIG.get('device_name', 'emulator-5554')
        self.app = app
        self.timeout = 10
        
        # 初始化Desired Capabilities
        self.desired_caps = {
            'platformName': self.platform,
            'deviceName': self.device_name,
            'automationName': 'UiAutomator2' if self.platform == 'Android' else 'XCUITest',
            'newCommandTimeout': 60
        }
        
        # 如果提供了应用路径或包名
        if app:
            if os.path.exists(app):
                # 本地应用文件
                self.desired_caps['app'] = app
            else:
                # 已安装的应用包名
                if self.platform == 'Android':
                    self.desired_caps['appPackage'] = app
                    self.desired_caps['appActivity'] = self._get_app_activity(app)
                else:
                    self.desired_caps['bundleId'] = app
        
        # 初始化驱动
        try:
            self.driver = webdriver.Remote('http://localhost:4723/wd/hub', self.desired_caps)
            self.driver.implicitly_wait(self.timeout)
            self.logger.info("成功初始化Appium驱动")
        except Exception as e:
            self.logger.error(f"初始化Appium驱动失败: {e}")
            raise
    
    def _get_app_activity(self, app_package):
        """
        获取应用的启动Activity（Android）
        :param app_package: 应用包名
        :return: 启动Activity
        """
        # 这里可以根据实际情况实现获取应用Activity的逻辑
        # 例如：通过aapt命令获取
        return '.MainActivity'
    
    def find_element(self, locator, by=AppiumBy.ID, timeout=None):
        """
        查找元素
        :param locator: 定位器
        :param by: 定位方式，默认ID
        :param timeout: 超时时间，默认使用全局配置
        :return: WebElement对象
        """
        try:
            wait_timeout = timeout or self.timeout
            element = WebDriverWait(self.driver, wait_timeout).until(
                EC.presence_of_element_located((by, locator))
            )
            self.logger.info(f"成功定位元素: {by}={locator}")
            return element
        except TimeoutException:
            self.logger.error(f"定位元素超时: {by}={locator}")
            raise
        except NoSuchElementException:
            self.logger.error(f"未找到元素: {by}={locator}")
            raise
    
    def click(self, locator, by=AppiumBy.ID, timeout=None):
        """
        点击元素
        :param locator: 定位器
        :param by: 定位方式，默认ID
        :param timeout: 超时时间，默认使用全局配置
        """
        element = self.find_element(locator, by, timeout)
        try:
            element.click()
            self.logger.info(f"成功点击元素: {by}={locator}")
        except Exception as e:
            self.logger.error(f"点击元素失败: {e}")
            raise
    
    def send_keys(self, locator, text, by=AppiumBy.ID, timeout=None):
        """
        输入文本
        :param locator: 定位器
        :param text: 要输入的文本
        :param by: 定位方式，默认ID
        :param timeout: 超时时间，默认使用全局配置
        """
        element = self.find_element(locator, by, timeout)
        try:
            element.clear()
            element.send_keys(text)
            self.logger.info(f"成功输入文本: {text} 到元素: {by}={locator}")
        except Exception as e:
            self.logger.error(f"输入文本失败: {e}")
            raise
    
    def get_text(self, locator, by=AppiumBy.ID, timeout=None):
        """
        获取元素文本
        :param locator: 定位器
        :param by: 定位方式，默认ID
        :param timeout: 超时时间，默认使用全局配置
        :return: 元素文本
        """
        element = self.find_element(locator, by, timeout)
        try:
            text = element.text
            self.logger.info(f"成功获取元素文本: {text} 来自元素: {by}={locator}")
            return text
        except Exception as e:
            self.logger.error(f"获取元素文本失败: {e}")
            raise
    
    def screenshot(self, filename):
        """
        截图
        :param filename: 截图文件名
        :return: 截图文件路径
        """
        try:
            # 确保截图目录存在
            if not os.path.exists(SCREENSHOT_DIR):
                os.makedirs(SCREENSHOT_DIR)
            
            screenshot_path = os.path.join(SCREENSHOT_DIR, filename)
            self.driver.save_screenshot(screenshot_path)
            self.logger.info(f"成功截图: {screenshot_path}")
            return screenshot_path
        except Exception as e:
            self.logger.error(f"截图失败: {e}")
            raise
    
    def close(self):
        """
        关闭Appium驱动
        """
        if self.driver:
            self.driver.quit()
            self.logger.info("成功关闭Appium驱动")
    
    def __enter__(self):
        """
        上下文管理器进入方法
        """
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        上下文管理器退出方法
        """
        self.close()
