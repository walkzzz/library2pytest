import pytest
import allure
import requests
from utils.logger import logger
from utils.testcase_reader import testcase_reader
from config.setting import BASE_URL

@allure.feature("API测试示例")
class TestAPIExample:
    """
    API测试示例类
    演示如何使用框架进行API测试
    """
    
    @allure.story("GET请求测试")
    def test_get_request(self):
        """
        测试GET请求获取用户列表
        """
        logger.info("开始测试GET请求获取用户列表")
        
        # 发送GET请求
        response = requests.get(f"{BASE_URL}/api/v1/users")
        
        # 验证响应状态码
        assert response.status_code == 200, f"预期状态码200，实际得到{response.status_code}"
        logger.info(f"GET请求成功，状态码: {response.status_code}")
        
        # 验证响应数据格式
        data = response.json()
        assert isinstance(data, list), f"预期返回列表格式，实际得到{type(data)}"
        logger.info(f"GET请求返回{len(data)}条用户数据")
        
        # 如果有数据，验证数据结构
        if data:
            user = data[0]
            assert "id" in user, "用户数据缺少id字段"
            assert "name" in user, "用户数据缺少name字段"
            assert "email" in user, "用户数据缺少email字段"
            logger.info(f"用户数据结构验证通过: {user}")
    
    @allure.story("POST请求测试")
    def test_post_request(self):
        """
        测试POST请求创建用户
        """
        logger.info("开始测试POST请求创建用户")
        
        # 准备测试数据
        user_data = {
            "name": "测试用户",
            "email": "test@example.com",
            "password": "test123"
        }
        
        # 发送POST请求
        response = requests.post(f"{BASE_URL}/api/v1/users", json=user_data)
        
        # 验证响应状态码
        assert response.status_code == 201, f"预期状态码201，实际得到{response.status_code}"
        logger.info(f"POST请求成功，状态码: {response.status_code}")
        
        # 验证响应数据
        created_user = response.json()
        assert created_user["name"] == user_data["name"], "创建的用户名不匹配"
        assert created_user["email"] == user_data["email"], "创建的邮箱不匹配"
        logger.info(f"用户创建成功: {created_user}")
    
    @allure.story("从YAML文件读取测试用例")
    def test_from_yaml_file(self):
        """
        从YAML文件读取测试用例并执行
        """
        logger.info("开始测试从YAML文件读取测试用例")
        
        # 读取YAML测试用例
        testcases = testcase_reader.read_testcases("samples/api/test_cases.yaml")
        logger.info(f"成功读取{len(testcases)}条测试用例")
        
        # 执行每条测试用例
        for testcase in testcases:
            with allure.step(f"执行测试用例: {testcase['id']} - {testcase['title']}"):
                logger.info(f"执行测试用例: {testcase['id']} - {testcase['title']}")
                
                # 获取测试用例数据
                test_data = testcase.get('test_data', {})
                method = test_data.get('method', 'GET')
                url = test_data.get('url', '')
                data = test_data.get('data', {})
                expected_status = test_data.get('expected_status', 200)
                
                # 发送请求
                full_url = f"{BASE_URL}{url}" if url.startswith('/') else url
                response = requests.request(method, full_url, json=data)
                
                # 验证响应状态码
                assert response.status_code == expected_status, \
                    f"测试用例{testcase['id']}失败: 预期状态码{expected_status}，实际得到{response.status_code}"
                
                logger.info(f"测试用例{testcase['id']}执行成功")
    
    @allure.story("参数化测试")
    @pytest.mark.parametrize("user_id,expected_status", [
        (1, 200),
        (999, 404),  # 不存在的用户ID
        ("invalid", 400)  # 无效的用户ID格式
    ])
    def test_get_user_by_id(self, user_id, expected_status):
        """
        测试根据ID获取用户，参数化测试示例
        """
        logger.info(f"开始测试根据ID获取用户，用户ID: {user_id}")
        
        # 发送GET请求
        response = requests.get(f"{BASE_URL}/api/v1/users/{user_id}")
        
        # 验证响应状态码
        assert response.status_code == expected_status, \
            f"获取用户{user_id}失败: 预期状态码{expected_status}，实际得到{response.status_code}"
        
        logger.info(f"获取用户{user_id}成功，状态码: {response.status_code}")
    
    @allure.story("PUT请求测试")
    def test_put_request(self):
        """
        测试PUT请求更新用户信息
        """
        logger.info("开始测试PUT请求更新用户信息")
        
        # 先创建一个测试用户
        create_data = {
            "name": "待更新用户",
            "email": "update@example.com",
            "password": "test123"
        }
        create_response = requests.post(f"{BASE_URL}/api/v1/users", json=create_data)
        assert create_response.status_code == 201, "创建测试用户失败"
        user_id = create_response.json()["id"]
        
        # 更新用户信息
        update_data = {
            "name": "已更新用户",
            "email": "updated@example.com"
        }
        update_response = requests.put(f"{BASE_URL}/api/v1/users/{user_id}", json=update_data)
        
        # 验证更新结果
        assert update_response.status_code == 200, f"更新用户失败，状态码: {update_response.status_code}"
        updated_user = update_response.json()
        assert updated_user["name"] == update_data["name"], "用户名更新失败"
        assert updated_user["email"] == update_data["email"], "邮箱更新失败"
        
        logger.info(f"用户更新成功: {updated_user}")
    
    @allure.story("DELETE请求测试")
    def test_delete_request(self):
        """
        测试DELETE请求删除用户
        """
        logger.info("开始测试DELETE请求删除用户")
        
        # 先创建一个测试用户
        create_data = {
            "name": "待删除用户",
            "email": "delete@example.com",
            "password": "test123"
        }
        create_response = requests.post(f"{BASE_URL}/api/v1/users", json=create_data)
        assert create_response.status_code == 201, "创建测试用户失败"
        user_id = create_response.json()["id"]
        
        # 删除用户
        delete_response = requests.delete(f"{BASE_URL}/api/v1/users/{user_id}")
        
        # 验证删除结果
        assert delete_response.status_code == 204, f"删除用户失败，状态码: {delete_response.status_code}"
        logger.info(f"用户删除成功，用户ID: {user_id}")
        
        # 验证用户确实已删除
        get_response = requests.get(f"{BASE_URL}/api/v1/users/{user_id}")
        assert get_response.status_code == 404, "用户删除后仍可访问"
        logger.info(f"验证用户已删除成功")
