from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config.setting import SELENIUM_CONFIG
from utils.logger import logger
import os
from config.setting import SCREENSHOT_DIR


class SeleniumLib:
    """
    Selenium自动化库封装
    """
    
    def __init__(self):
        """
        初始化Selenium驱动
        """
        self.driver = None
        self.logger = logger
        self.implicit_wait = SELENIUM_CONFIG.get('implicit_wait', 10)
        self.page_load_timeout = SELENIUM_CONFIG.get('page_load_timeout', 30)
        
        # 创建Chrome选项
        chrome_options = Options()
        # 添加常用选项
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--ignore-certificate-errors')
        
        # 初始化驱动
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            self.driver.implicitly_wait(self.implicit_wait)
            self.driver.set_page_load_timeout(self.page_load_timeout)
            self.logger.info("成功初始化Selenium驱动")
        except Exception as e:
            self.logger.error(f"初始化Selenium驱动失败: {e}")
            raise
    
    def get(self, url):
        """
        打开URL
        :param url: 目标URL
        """
        try:
            self.logger.info(f"打开URL: {url}")
            self.driver.get(url)
            self.logger.info(f"成功打开URL: {url}")
        except Exception as e:
            self.logger.error(f"打开URL失败: {e}")
            raise
    
    def find_element(self, locator, by=By.CSS_SELECTOR, timeout=None):
        """
        查找元素
        :param locator: 定位器
        :param by: 定位方式，默认CSS_SELECTOR
        :param timeout: 超时时间，默认使用全局配置
        :return: WebElement对象
        """
        try:
            wait_timeout = timeout or self.implicit_wait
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
    
    def find_elements(self, locator, by=By.CSS_SELECTOR, timeout=None):
        """
        查找多个元素
        :param locator: 定位器
        :param by: 定位方式，默认CSS_SELECTOR
        :param timeout: 超时时间，默认使用全局配置
        :return: WebElement对象列表
        """
        try:
            wait_timeout = timeout or self.implicit_wait
            elements = WebDriverWait(self.driver, wait_timeout).until(
                EC.presence_of_all_elements_located((by, locator))
            )
            self.logger.info(f"成功定位{len(elements)}个元素: {by}={locator}")
            return elements
        except TimeoutException:
            self.logger.error(f"定位元素超时: {by}={locator}")
            raise
    
    def click(self, locator, by=By.CSS_SELECTOR, timeout=None):
        """
        点击元素
        :param locator: 定位器
        :param by: 定位方式，默认CSS_SELECTOR
        :param timeout: 超时时间，默认使用全局配置
        """
        element = self.find_element(locator, by, timeout)
        try:
            element.click()
            self.logger.info(f"成功点击元素: {by}={locator}")
        except Exception as e:
            self.logger.error(f"点击元素失败: {e}")
            raise
    
    def send_keys(self, locator, text, by=By.CSS_SELECTOR, timeout=None):
        """
        输入文本
        :param locator: 定位器
        :param text: 要输入的文本
        :param by: 定位方式，默认CSS_SELECTOR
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
    
    def get_text(self, locator, by=By.CSS_SELECTOR, timeout=None):
        """
        获取元素文本
        :param locator: 定位器
        :param by: 定位方式，默认CSS_SELECTOR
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
    
    def get_attribute(self, locator, attribute, by=By.CSS_SELECTOR, timeout=None):
        """
        获取元素属性
        :param locator: 定位器
        :param attribute: 属性名
        :param by: 定位方式，默认CSS_SELECTOR
        :param timeout: 超时时间，默认使用全局配置
        :return: 元素属性值
        """
        element = self.find_element(locator, by, timeout)
        try:
            value = element.get_attribute(attribute)
            self.logger.info(f"成功获取元素属性: {attribute}={value} 来自元素: {by}={locator}")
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
            self.driver.save_screenshot(screenshot_path)
            self.logger.info(f"成功截图: {screenshot_path}")
            return screenshot_path
        except Exception as e:
            self.logger.error(f"截图失败: {e}")
            raise
    
    def close(self):
        """
        关闭浏览器
        """
        if self.driver:
            self.driver.quit()
            self.logger.info("成功关闭Selenium驱动")
    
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
