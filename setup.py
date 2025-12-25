from setuptools import setup, find_packages
import os

# 读取README.md文件作为long_description
with open(os.path.join(os.path.dirname(__file__), 'README.md'), 'r', encoding='utf-8') as f:
    long_description = f.read()

# 读取requirements.txt文件作为install_requires
with open(os.path.join(os.path.dirname(__file__), 'requirements.txt'), 'r', encoding='utf-8') as f:
    install_requires = [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    # 项目名称
    name='library2pytest',
    
    # 版本号
    version='1.0.0',
    
    # 作者信息
    author='Automation Engineer',
    author_email='contact@example.com',
    
    # 项目描述
    description='一个功能全面的自动化测试框架，支持API、Web、桌面和移动自动化测试',
    long_description=long_description,
    long_description_content_type='text/markdown',
    
    # 项目URL
    url='https://github.com/your-repo/library2pytest',
    project_urls={
        'Documentation': 'https://your-repo.github.io/library2pytest/',
        'Source Code': 'https://github.com/your-repo/library2pytest',
        'Issues': 'https://github.com/your-repo/library2pytest/issues',
    },
    
    # 许可证
    license='MIT',
    
    # 项目分类
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Intended Audience :: QA Engineers',
        'Topic :: Software Development :: Testing',
        'Topic :: Software Development :: Quality Assurance',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Operating System :: OS Independent',
        'Operating System :: Microsoft :: Windows',
        'Operating System :: POSIX :: Linux',
        'Operating System :: MacOS',
    ],
    
    # Python版本要求
    python_requires='>=3.12',
    
    # 包搜索路径
    packages=find_packages(exclude=['test_cases', 'data', 'logs', 'reports', 'samples', '.pytest_cache', '.trae', '.vscode', 'venv']),
    
    # 依赖列表
    install_requires=install_requires,
    
    # 包含的数据文件
    include_package_data=True,
    package_data={
        'config': ['*.yaml'],
    },
    
    # 排除的数据文件
    exclude_package_data={
        '__pycache__': ['*.pyc'],
        '': ['.gitignore', '*.pyc'],
    },
    
    # 入口点
    entry_points={
        'console_scripts': [
            'library2pytest=config.setting:main',
        ],
    },
    
    # 测试配置
    test_suite='test_cases',
    tests_require=['pytest'],
    
    # 命令行工具
    scripts=[],
    
    # 平台要求
    platforms=['any'],
    
    # 关键字
    keywords='automation testing pytest api web desktop mobile',
    
    # 包数据
    zip_safe=False,
)
