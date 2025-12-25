from playwright.sync_api import sync_playwright
from config.setting import PLAYWRIGHT_CONFIG
from utils.logger import logger
import os
from config.setting import SCREENSHOT_DIR


class PlaywrightLib:
    """
    Playwright自动化库封装
    """
    
    def __init__(self, browser_type="chromium"):
        """
        初始化Playwright驱动
        :param browser_type: 浏览器类型，可选值：chromium, firefox, webkit
        """
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        self.browser_type = browser_type
        self.logger = logger
        self.headless = PLAYWRIGHT_CONFIG.get('headless', False)
        self.timeout = PLAYWRIGHT_CONFIG.get('timeout', 30000)
        
        try:
            self.playwright = sync_playwright().start()
            self.browser = getattr(self.playwright, browser_type).launch(
                headless=self.headless,
                timeout=self.timeout
            )
            self.context = self.browser.new_context()
            self.page = self.context.new_page()
            self.logger.info("成功初始化Playwright驱动")
        except Exception as e:
            self.logger.error(f"初始化Playwright驱动失败: {e}")
            self.close()
            raise
    
    def get(self, url):
        """
        打开URL
        :param url: 目标URL
        """
        try:
            self.logger.info(f"打开URL: {url}")
            self.page.goto(url, timeout=self.timeout)
            self.logger.info(f"成功打开URL: {url}")
        except Exception as e:
            self.logger.error(f"打开URL失败: {e}")
            raise
    
    def find_element(self, locator, timeout=None):
        """
        查找元素
        :param locator: 定位器，CSS选择器或XPath
        :param timeout: 超时时间，默认使用全局配置
        :return: ElementHandle对象
        """
        try:
            wait_timeout = timeout or self.timeout
            element = self.page.locator(locator).wait_for(timeout=wait_timeout)
            self.logger.info(f"成功定位元素: {locator}")
            return element
        except Exception as e:
            self.logger.error(f"定位元素失败: {e}")
            raise
    
    def click(self, locator, timeout=None):
        """
        点击元素
        :param locator: 定位器，CSS选择器或XPath
        :param timeout: 超时时间，默认使用全局配置
        """
        try:
            wait_timeout = timeout or self.timeout
            self.logger.info(f"点击元素: {locator}")
            self.page.locator(locator).click(timeout=wait_timeout)
            self.logger.info(f"成功点击元素: {locator}")
        except Exception as e:
            self.logger.error(f"点击元素失败: {e}")
            raise
    
    def send_keys(self, locator, text, timeout=None):
        """
        输入文本
        :param locator: 定位器，CSS选择器或XPath
        :param text: 要输入的文本
        :param timeout: 超时时间，默认使用全局配置
        """
        try:
            wait_timeout = timeout or self.timeout
            self.logger.info(f"输入文本: {text} 到元素: {locator}")
            self.page.locator(locator).fill(text, timeout=wait_timeout)
            self.logger.info(f"成功输入文本: {text} 到元素: {locator}")
        except Exception as e:
            self.logger.error(f"输入文本失败: {e}")
            raise
    
    def get_text(self, locator, timeout=None):
        """
        获取元素文本
        :param locator: 定位器，CSS选择器或XPath
        :param timeout: 超时时间，默认使用全局配置
        :return: 元素文本
        """
        try:
            wait_timeout = timeout or self.timeout
            text = self.page.locator(locator).text_content(timeout=wait_timeout)
            self.logger.info(f"成功获取元素文本: {text} 来自元素: {locator}")
            return text
        except Exception as e:
            self.logger.error(f"获取元素文本失败: {e}")
            raise
    
    def get_attribute(self, locator, attribute, timeout=None):
        """
        获取元素属性
        :param locator: 定位器，CSS选择器或XPath
        :param attribute: 属性名
        :param timeout: 超时时间，默认使用全局配置
        :return: 元素属性值
        """
        try:
            wait_timeout = timeout or self.timeout
            value = self.page.locator(locator).get_attribute(attribute, timeout=wait_timeout)
            self.logger.info(f"成功获取元素属性: {attribute}={value} 来自元素: {locator}")
            return value
        except Exception as e:
            self.logger.error(f"获取元素属性失败: {e}")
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
            self.page.screenshot(path=screenshot_path)
            self.logger.info(f"成功截图: {screenshot_path}")
            return screenshot_path
        except Exception as e:
            self.logger.error(f"截图失败: {e}")
            raise
    
    def close(self):
        """
        关闭Playwright
        """
        if self.page:
            self.page.close()
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
        self.logger.info("成功关闭Playwright驱动")
    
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
