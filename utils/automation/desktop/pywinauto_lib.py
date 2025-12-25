from pywinauto import Application
from pywinauto.findwindows import find_window, WindowNotFoundError
from pywinauto.win32functions import SetForegroundWindow
from config.setting import PYWINAUTO_CONFIG
from utils.logger import logger


class PyWinAutoLib:
    """
    PyWinAuto自动化库封装
    用于Windows桌面应用自动化测试
    """
    
    def __init__(self):
        """
        初始化PyWinAuto库
        """
        self.app = None
        self.window = None
        self.logger = logger
        self.timeout = PYWINAUTO_CONFIG.get('timeout', 10)
        self.backend = PYWINAUTO_CONFIG.get('backend', 'uia')
        self.logger.info("成功初始化PyWinAuto库")
    
    def start_app(self, app_path):
        """
        启动应用程序
        :param app_path: 应用程序路径
        """
        try:
            self.logger.info(f"启动应用程序: {app_path}")
            self.app = Application(backend=self.backend).start(app_path)
            self.logger.info(f"成功启动应用程序: {app_path}")
        except Exception as e:
            self.logger.error(f"启动应用程序失败: {e}")
            raise
    
    def connect_app(self, window_title=None, process=None, timeout=None):
        """
        连接到已运行的应用程序
        :param window_title: 窗口标题
        :param process: 进程ID
        :param timeout: 超时时间
        """
        try:
            wait_timeout = timeout or self.timeout
            
            if window_title:
                self.logger.info(f"连接到应用程序，窗口标题: {window_title}")
                self.app = Application(backend=self.backend).connect(
                    title_re=f".*{window_title}.*", timeout=wait_timeout
                )
            elif process:
                self.logger.info(f"连接到应用程序，进程ID: {process}")
                self.app = Application(backend=self.backend).connect(
                    process=process, timeout=wait_timeout
                )
            else:
                raise ValueError("必须提供窗口标题或进程ID")
            
            self.logger.info("成功连接到应用程序")
        except Exception as e:
            self.logger.error(f"连接到应用程序失败: {e}")
            raise
    
    def get_window(self, window_title=None, timeout=None):
        """
        获取应用程序窗口
        :param window_title: 窗口标题
        :param timeout: 超时时间
        :return: 窗口对象
        """
        try:
            wait_timeout = timeout or self.timeout
            
            if window_title:
                self.logger.info(f"获取窗口，标题: {window_title}")
                self.window = self.app.window(title_re=f".*{window_title}.*")
            else:
                self.logger.info("获取应用程序主窗口")
                self.window = self.app.top_window()
            
            # 等待窗口可见
            self.window.wait('visible', timeout=wait_timeout)
            self.logger.info(f"成功获取窗口: {self.window.window_text()}")
            return self.window
        except Exception as e:
            self.logger.error(f"获取窗口失败: {e}")
            raise
    
    def set_foreground(self, window_title=None):
        """
        将窗口置于前台
        :param window_title: 窗口标题
        """
        try:
            if window_title:
                window = self.get_window(window_title)
            else:
                window = self.window
            
            self.logger.info(f"将窗口置于前台: {window.window_text()}")
            window.set_focus()
            self.logger.info("成功将窗口置于前台")
        except Exception as e:
            self.logger.error(f"将窗口置于前台失败: {e}")
            raise
    
    def click(self, control_identifiers, window_title=None, timeout=None):
        """
        点击控件
        :param control_identifiers: 控件标识符，可以是字典或字符串
        :param window_title: 窗口标题
        :param timeout: 超时时间
        """
        try:
            wait_timeout = timeout or self.timeout
            
            if window_title:
                window = self.get_window(window_title)
            else:
                window = self.window
            
            self.logger.info(f"点击控件: {control_identifiers}")
            window.child_window(**control_identifiers).click_input(timeout=wait_timeout)
            self.logger.info(f"成功点击控件: {control_identifiers}")
        except Exception as e:
            self.logger.error(f"点击控件失败: {e}")
            raise
    
    def send_keys(self, control_identifiers, text, window_title=None, timeout=None):
        """
        向控件发送按键
        :param control_identifiers: 控件标识符，可以是字典或字符串
        :param text: 要发送的文本
        :param window_title: 窗口标题
        :param timeout: 超时时间
        """
        try:
            wait_timeout = timeout or self.timeout
            
            if window_title:
                window = self.get_window(window_title)
            else:
                window = self.window
            
            self.logger.info(f"向控件发送文本: {text}，控件: {control_identifiers}")
            control = window.child_window(**control_identifiers)
            control.wait('visible', timeout=wait_timeout)
            control.set_focus()
            control.type_keys(text)
            self.logger.info(f"成功向控件发送文本: {text}")
        except Exception as e:
            self.logger.error(f"向控件发送文本失败: {e}")
            raise
    
    def get_text(self, control_identifiers, window_title=None, timeout=None):
        """
        获取控件文本
        :param control_identifiers: 控件标识符，可以是字典或字符串
        :param window_title: 窗口标题
        :param timeout: 超时时间
        :return: 控件文本
        """
        try:
            wait_timeout = timeout or self.timeout
            
            if window_title:
                window = self.get_window(window_title)
            else:
                window = self.window
            
            self.logger.info(f"获取控件文本，控件: {control_identifiers}")
            control = window.child_window(**control_identifiers)
            control.wait('visible', timeout=wait_timeout)
            text = control.window_text()
            self.logger.info(f"成功获取控件文本: {text}")
            return text
        except Exception as e:
            self.logger.error(f"获取控件文本失败: {e}")
            raise
    
    def close(self):
        """
        关闭应用程序
        """
        if self.app:
            try:
                self.logger.info("关闭应用程序")
                self.app.kill()
                self.logger.info("成功关闭应用程序")
            except Exception as e:
                self.logger.error(f"关闭应用程序失败: {e}")
                raise
    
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
