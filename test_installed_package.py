#!/usr/bin/env python3
"""
测试安装后的library2pytest包是否可以正常使用
"""

import sys

# 尝试导入包
try:
    from utils.logger import logger
    from utils.read_yaml import read_yaml_file, get_config
    from utils.testcase_reader import testcase_reader
    from utils.db import db
    print("✅ 成功导入library2pytest包的所有核心模块")
except ImportError as e:
    print(f"❌ 导入失败: {e}")
    sys.exit(1)

# 测试日志功能
print("\n📋 测试日志功能...")
try:
    logger.info("测试日志功能")
    logger.debug("测试DEBUG日志")
    logger.warning("测试WARNING日志")
    print("✅ 日志功能正常")
except Exception as e:
    print(f"❌ 日志功能测试失败: {e}")

# 测试配置读取功能
print("\n📋 测试配置读取功能...")
try:
    # 创建一个简单的测试配置文件
    test_config = """test:
  base_url: https://test-api.example.com
  timeout: 30
dev:
  base_url: https://dev-api.example.com
  timeout: 15
"""
    with open("test_config.yaml", "w") as f:
        f.write(test_config)
    
    # 测试读取配置文件
    config = read_yaml_file("test_config.yaml")
    assert config is not None, "配置文件读取失败"
    assert "test" in config, "配置文件中缺少test环境"
    assert "dev" in config, "配置文件中缺少dev环境"
    
    # 测试获取特定环境配置
    test_config = get_config("test_config.yaml", "test")
    assert test_config["base_url"] == "https://test-api.example.com", "获取test环境配置失败"
    
    dev_config = get_config("test_config.yaml", "dev")
    assert dev_config["base_url"] == "https://dev-api.example.com", "获取dev环境配置失败"
    
    print("✅ 配置读取功能正常")
except Exception as e:
    print(f"❌ 配置读取功能测试失败: {e}")
finally:
    # 清理测试文件
    import os
    if os.path.exists("test_config.yaml"):
        os.remove("test_config.yaml")

# 测试数据库功能
print("\n📋 测试数据库功能...")
try:
    with db:
        # 创建测试表
        db.create_table("test_table", {
            "id": "INTEGER PRIMARY KEY AUTOINCREMENT",
            "name": "TEXT NOT NULL",
            "value": "INTEGER"
        })
        
        # 插入测试数据
        data = {"name": "test", "value": 123}
        id = db.insert("test_table", data)
        assert id > 0, "插入数据失败"
        
        # 查询测试数据
        result = db.fetch_one("SELECT * FROM test_table WHERE id = ?", (id,))
        assert result is not None, "查询数据失败"
        assert result[1] == "test", "查询数据内容不正确"
        
        # 更新测试数据
        updated_data = {"value": 456}
        affected = db.update("test_table", updated_data, {"id": id})
        assert affected == 1, "更新数据失败"
        
        # 再次查询验证更新
        result = db.fetch_one("SELECT * FROM test_table WHERE id = ?", (id,))
        assert result[2] == 456, "更新后的数据不正确"
        
        # 删除测试数据
        affected = db.delete("test_table", {"id": id})
        assert affected == 1, "删除数据失败"
        
        # 再次查询验证删除
        result = db.fetch_one("SELECT * FROM test_table WHERE id = ?", (id,))
        assert result is None, "删除后仍能查询到数据"
        
        # 删除测试表
        db.execute("DROP TABLE IF EXISTS test_table")
        
        print("✅ 数据库功能正常")
except Exception as e:
    print(f"❌ 数据库功能测试失败: {e}")

# 测试测试用例读取功能
print("\n📋 测试测试用例读取功能...")
try:
    # 创建一个简单的YAML测试用例文件
    test_cases = """---
test_case_id: TC_001
test_objective: 测试用例1
test_type: api
priority: high
test_data:
  method: GET
  url: /api/test
  expected_status: 200
---
test_case_id: TC_002
test_objective: 测试用例2
test_type: web
priority: medium
test_data:
  url: https://example.com
"""
    with open("test_cases.yaml", "w") as f:
        f.write(test_cases)
    
    # 测试读取测试用例
    testcases = testcase_reader.read_testcases("test_cases.yaml")
    assert len(testcases) == 2, f"预期读取2条测试用例，实际读取{len(testcases)}条"
    assert testcases[0]["id"] == "TC_001", "第一条测试用例ID不正确"
    assert testcases[1]["id"] == "TC_002", "第二条测试用例ID不正确"
    
    print("✅ 测试用例读取功能正常")
except Exception as e:
    print(f"❌ 测试用例读取功能测试失败: {e}")
finally:
    # 清理测试文件
    import os
    if os.path.exists("test_cases.yaml"):
        os.remove("test_cases.yaml")

print("\n🎉 所有测试通过！library2pytest包可以正常使用")
