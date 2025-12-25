from utils.logger import logger


class AutomationLib:
    """
    自动化库统一入口类
    支持Web、桌面、移动自动化
    """
    
    def __init__(self, lib_type="web", driver_type="chrome"):
        """
        初始化自动化库
        :param lib_type: 自动化类型，可选值：web, desktop, mobile
        :param driver_type: 驱动类型，如：chrome, firefox, edge, pywinauto, appium等
        """
        self.lib_type = lib_type
        self.driver_type = driver_type
        self.driver = None
        self.logger = logger
        
        # 延迟导入，避免循环依赖
        if lib_type == "web":
            if driver_type == "selenium":
                from utils.automation.web.selenium_lib import SeleniumLib
                self.driver = SeleniumLib()
            elif driver_type == "playwright":
                from utils.automation.web.playwright_lib import PlaywrightLib
                self.driver = PlaywrightLib()
            else:
                raise ValueError(f"不支持的Web驱动类型: {driver_type}")
        elif lib_type == "desktop":
            if driver_type == "pywinauto":
                from utils.automation.desktop.pywinauto_lib import PyWinAutoLib
                self.driver = PyWinAutoLib()
            else:
                raise ValueError(f"不支持的桌面驱动类型: {driver_type}")
        elif lib_type == "mobile":
            if driver_type == "appium":
                from utils.automation.mobile.appium_lib import AppiumLib
                self.driver = AppiumLib()
            else:
                raise ValueError(f"不支持的移动驱动类型: {driver_type}")
        else:
            raise ValueError(f"不支持的自动化类型: {lib_type}")
        
        self.logger.info(f"成功初始化{lib_type}自动化库，驱动类型: {driver_type}")
    
    def __getattr__(self, name):
        """
        转发方法调用到具体的驱动实例
        """
        if hasattr(self.driver, name):
            return getattr(self.driver, name)
        else:
            raise AttributeError(f"{self.lib_type}自动化库不支持{name}方法")
    
    def close(self):
        """
        关闭自动化驱动
        """
        if self.driver:
            self.driver.close()
            self.logger.info(f"成功关闭{self.lib_type}自动化驱动")
    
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
