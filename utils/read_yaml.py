import yaml
import os


def read_yaml_file(file_path):
    """
    读取yaml文件
    :param file_path: yaml文件路径
    :return: yaml文件内容
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"文件不存在: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def get_config(config_file, env=None):
    """
    获取配置
    :param config_file: 配置文件路径
    :param env: 环境名称
    :return: 配置内容
    """
    config = read_yaml_file(config_file)
    if env and env in config:
        return config[env]
    return config
