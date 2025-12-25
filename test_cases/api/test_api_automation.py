import os
import pytest
import allure
import requests
from utils.logger import logger
from config.setting import BASE_URL


@allure.feature("API自动化测试")
class TestApiAutomation:
    """
    API自动化测试类，测试API自动化库的核心功能
    """
    
    @allure.story("API基础测试")
    def test_api_base_url(self):
        """
        测试API基础URL配置
        """
        logger.info("开始测试API基础URL配置")
        
        assert BASE_URL is not None, "API基础URL不能为空"
        assert isinstance(BASE_URL, str), "API基础URL必须是字符串类型"
        assert BASE_URL.startswith("http"), "API基础URL必须以http或https开头"
        
        logger.info(f"API基础URL配置正确: {BASE_URL}")
    
    @allure.story("API请求测试")
    def test_api_get_request(self):
        """
        测试API GET请求功能
        """
        logger.info("开始测试API GET请求功能")
        
        # 使用requests库测试基本的GET请求
        try:
            # 测试访问示例API
            response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
            logger.info(f"GET请求成功，状态码: {response.status_code}")
            
            # 验证状态码
            assert response.status_code == 200, f"GET请求失败，状态码: {response.status_code}"
            
            # 验证响应内容
            response_json = response.json()
            assert isinstance(response_json, dict), "GET请求响应内容不是JSON格式"
            assert "id" in response_json, "GET请求响应缺少id字段"
            assert response_json["id"] == 1, f"GET请求响应id字段值不正确: {response_json['id']}"
            
            logger.info(f"GET请求响应内容正确: {response_json}")
        except Exception as e:
            logger.error(f"API GET请求测试失败: {e}")
            assert False, f"API GET请求测试失败: {e}"
    
    @allure.story("API请求测试")
    def test_api_post_request(self):
        """
        测试API POST请求功能
        """
        logger.info("开始测试API POST请求功能")
        
        # 使用requests库测试基本的POST请求
        try:
            # 测试发送POST请求到示例API
            payload = {
                "title": "测试标题",
                "body": "测试内容",
                "userId": 1
            }
            response = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)
            logger.info(f"POST请求成功，状态码: {response.status_code}")
            
            # 验证状态码
            assert response.status_code == 201, f"POST请求失败，状态码: {response.status_code}"
            
            # 验证响应内容
            response_json = response.json()
            assert isinstance(response_json, dict), "POST请求响应内容不是JSON格式"
            assert "id" in response_json, "POST请求响应缺少id字段"
            assert response_json["title"] == payload["title"], f"POST请求响应title字段值不正确"
            assert response_json["body"] == payload["body"], f"POST请求响应body字段值不正确"
            
            logger.info(f"POST请求响应内容正确: {response_json}")
        except Exception as e:
            logger.error(f"API POST请求测试失败: {e}")
            assert False, f"API POST请求测试失败: {e}"
    
    @allure.story("API请求测试")
    def test_api_put_request(self):
        """
        测试API PUT请求功能
        """
        logger.info("开始测试API PUT请求功能")
        
        # 使用requests库测试基本的PUT请求
        try:
            # 测试发送PUT请求到示例API
            payload = {
                "id": 1,
                "title": "更新后的测试标题",
                "body": "更新后的测试内容",
                "userId": 1
            }
            response = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=payload)
            logger.info(f"PUT请求成功，状态码: {response.status_code}")
            
            # 验证状态码
            assert response.status_code == 200, f"PUT请求失败，状态码: {response.status_code}"
            
            # 验证响应内容
            response_json = response.json()
            assert isinstance(response_json, dict), "PUT请求响应内容不是JSON格式"
            assert response_json["title"] == payload["title"], f"PUT请求响应title字段值不正确"
            assert response_json["body"] == payload["body"], f"PUT请求响应body字段值不正确"
            
            logger.info(f"PUT请求响应内容正确: {response_json}")
        except Exception as e:
            logger.error(f"API PUT请求测试失败: {e}")
            assert False, f"API PUT请求测试失败: {e}"
    
    @allure.story("API请求测试")
    def test_api_delete_request(self):
        """
        测试API DELETE请求功能
        """
        logger.info("开始测试API DELETE请求功能")
        
        # 使用requests库测试基本的DELETE请求
        try:
            # 测试发送DELETE请求到示例API
            response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
            logger.info(f"DELETE请求成功，状态码: {response.status_code}")
            
            # 验证状态码
            assert response.status_code == 200, f"DELETE请求失败，状态码: {response.status_code}"
            
            # 验证响应内容
            response_json = response.json()
            assert isinstance(response_json, dict), "DELETE请求响应内容不是JSON格式"
            assert response_json == {}, "DELETE请求响应内容应为空对象"
            
            logger.info(f"DELETE请求响应内容正确: {response_json}")
        except Exception as e:
            logger.error(f"API DELETE请求测试失败: {e}")
            assert False, f"API DELETE请求测试失败: {e}"
    
    @allure.story("API异常处理测试")
    def test_api_invalid_url(self):
        """
        测试访问无效的API URL
        """
        logger.info("开始测试访问无效的API URL")
        
        try:
            response = requests.get("https://invalid-url-example.com")
            logger.warning(f"访问无效URL返回状态码: {response.status_code}")
        except requests.exceptions.RequestException as e:
            logger.info(f"访问无效URL正确抛出了异常: {e}")
            assert True
        except Exception as e:
            logger.error(f"访问无效URL抛出了非预期的异常: {e}")
            assert False, f"访问无效URL应该抛出requests.exceptions.RequestException，而不是{type(e).__name__}"
    
    @allure.story("API异常处理测试")
    def test_api_not_found(self):
        """
        测试访问不存在的API端点
        """
        logger.info("开始测试访问不存在的API端点")
        
        try:
            response = requests.get("https://jsonplaceholder.typicode.com/non_existent_endpoint")
            logger.info(f"访问不存在的API端点，状态码: {response.status_code}")
            
            # 验证状态码
            assert response.status_code == 404, f"访问不存在的API端点应返回404状态码，实际返回: {response.status_code}"
        except Exception as e:
            logger.error(f"测试访问不存在的API端点失败: {e}")
            assert False, f"测试访问不存在的API端点失败: {e}"
    
    @allure.story("API响应验证测试")
    def test_api_response_headers(self):
        """
        测试API响应头验证
        """
        logger.info("开始测试API响应头验证")
        
        try:
            response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
            
            # 验证响应头
            assert "Content-Type" in response.headers, "API响应缺少Content-Type头"
            assert response.headers["Content-Type"] == "application/json; charset=utf-8", f"API响应Content-Type头不正确: {response.headers['Content-Type']}"
            
            logger.info(f"API响应头验证通过: {response.headers}")
        except Exception as e:
            logger.error(f"API响应头验证测试失败: {e}")
            assert False, f"API响应头验证测试失败: {e}"
    
    @allure.story("API参数测试")
    def test_api_query_params(self):
        """
        测试API查询参数功能
        """
        logger.info("开始测试API查询参数功能")
        
        try:
            # 测试带查询参数的GET请求
            params = {"userId": 1}
            response = requests.get("https://jsonplaceholder.typicode.com/posts", params=params)
            
            # 验证状态码
            assert response.status_code == 200, f"带查询参数的GET请求失败，状态码: {response.status_code}"
            
            # 验证响应内容
            response_json = response.json()
            assert isinstance(response_json, list), "带查询参数的GET请求响应内容不是JSON数组格式"
            assert len(response_json) > 0, "带查询参数的GET请求响应内容为空"
            
            # 验证所有响应项的userId字段值
            for item in response_json:
                assert item["userId"] == 1, f"带查询参数的GET请求响应中userId字段值不正确: {item['userId']}"
            
            logger.info(f"带查询参数的GET请求成功，返回{len(response_json)}条记录")
        except Exception as e:
            logger.error(f"API查询参数测试失败: {e}")
            assert False, f"API查询参数测试失败: {e}"
    
    @allure.story("API认证测试")
    def test_api_basic_auth(self):
        """
        测试API基本认证功能
        """
        logger.info("开始测试API基本认证功能")
        
        try:
            # 测试带基本认证的GET请求
            # 使用jsonplaceholder的认证测试端点
            response = requests.get("https://jsonplaceholder.typicode.com/posts/1", auth=("user", "pass"))
            
            # 验证状态码（jsonplaceholder实际上不验证认证，但应返回200）
            assert response.status_code == 200, f"带基本认证的GET请求失败，状态码: {response.status_code}"
            
            logger.info("API基本认证测试通过")
        except Exception as e:
            logger.error(f"API基本认证测试失败: {e}")
            assert False, f"API基本认证测试失败: {e}"
    
    @allure.story("API性能测试")
    def test_api_response_time(self):
        """
        测试API响应时间
        """
        logger.info("开始测试API响应时间")
        
        try:
            response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
            
            # 获取响应时间（单位：秒）
            response_time = response.elapsed.total_seconds()
            logger.info(f"API响应时间: {response_time}秒")
            
            # 验证响应时间（应小于3秒）
            assert response_time < 3, f"API响应时间过长: {response_time}秒，超过预期的3秒"
            
            logger.info("API响应时间测试通过")
        except Exception as e:
            logger.error(f"API响应时间测试失败: {e}")
            assert False, f"API响应时间测试失败: {e}"
    
    @allure.story("API批量请求测试")
    def test_api_batch_requests(self):
        """
        测试API批量请求
        """
        logger.info("开始测试API批量请求")
        
        try:
            # 测试发送多个请求
            endpoints = ["/posts/1", "/posts/2", "/posts/3"]
            base_url = "https://jsonplaceholder.typicode.com"
            
            for endpoint in endpoints:
                url = f"{base_url}{endpoint}"
                response = requests.get(url)
                assert response.status_code == 200, f"批量请求中{endpoint}失败，状态码: {response.status_code}"
                logger.info(f"批量请求中{endpoint}成功")
            
            logger.info(f"成功完成{len(endpoints)}个批量请求")
        except Exception as e:
            logger.error(f"API批量请求测试失败: {e}")
            assert False, f"API批量请求测试失败: {e}"
