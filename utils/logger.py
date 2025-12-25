import logging
import os
from config.setting import LOG_LEVEL, LOG_FORMAT, LOG_FILE, BASE_DIR


def get_logger(name=None):
    """
    获取日志记录器
    :param name: 日志记录器名称
    :return: 日志记录器
    """
    # 创建日志记录器
    logger = logging.getLogger(name)
    
    # 设置日志级别
    logger.setLevel(getattr(logging, LOG_LEVEL.upper()))
    
    # 避免重复添加处理器
    if not logger.handlers:
        # 创建控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, LOG_LEVEL.upper()))
        
        # 创建文件处理器
        log_file_path = os.path.join(BASE_DIR, LOG_FILE)
        # 确保日志目录存在
        log_dir = os.path.dirname(log_file_path)
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        file_handler = logging.FileHandler(log_file_path, encoding='utf-8')
        file_handler.setLevel(getattr(logging, LOG_LEVEL.upper()))
        
        # 创建日志格式器
        formatter = logging.Formatter(LOG_FORMAT)
        
        # 为处理器设置格式
        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)
        
        # 为日志记录器添加处理器
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)
    
    return logger


# 默认日志记录器
logger = get_logger()
