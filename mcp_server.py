"""
滴答清单 MCP 服务器定义
"""

import os
import dotenv
from fastmcp import FastMCP

# 导入工具模块
from tools.task_tools import register_task_tools
from tools.project_tools import register_project_tools
from tools.tag_tools import register_tag_tools
from tools.analytics_tools import register_analytics_tools
from tools.goal_tools import register_goal_tools
from tools.official_api import APIError, init_api

# 载入 .env（若存在）
dotenv.load_dotenv()

# --- 鉴权逻辑 ---
EXPECTED_API_KEY = os.environ.get("MCP_API_KEY", "123") # 从环境变量获取，默认'123'

def create_server(auth_info=None):
    """
    创建并配置MCP服务器

    Args:
        auth_info: 认证信息字典，包含token或email/password

    Returns:
        配置好的MCP服务器实例
    """
    # OAuth 初始化：仅使用 .env（.env-only）
    try:
        init_api()
        print("已初始化官方API 客户端（.env-only）")
    except Exception as e:
        print(f"警告：未能初始化官方API（可能尚未完成 OAuth 认证 .env）：{e}")

    try:
        print(f"期望的 MCP API Key: {EXPECTED_API_KEY}") # 确认环境变量已加载

        # 创建简化版服务器，移除认证逻辑以支持本地测试
        server = FastMCP(
            name="didatodolist-mcp",
            instructions="滴答清单MCP服务，允许AI模型通过MCP协议操作滴答清单待办事项。"
        )

        # 注册所有工具（auth_info 现已不再必须）
        register_task_tools(server, auth_info or {})
        register_project_tools(server, auth_info or {})
        register_tag_tools(server, auth_info or {})
        register_analytics_tools(server, auth_info or {})
        register_goal_tools(server, auth_info or {})

        print("滴答清单MCP服务初始化成功。")
        return server

    except APIError as e:
        print(f"滴答清单API认证失败: {e.message}")
        raise
    except Exception as e:
        print(f"初始化MCP服务器失败: {str(e)}")
        raise


if __name__ == "__main__":
    # 从环境变量或配置文件加载认证信息
    dida_auth = {
        "token": os.environ.get("DIDA_TOKEN"),
    }

    if not os.environ.get("MCP_API_KEY"):
        print("警告：未设置 MCP_API_KEY 环境变量，将使用默认值 '123'")
    else:
        print(f"MCP_API_KEY 已设置为: {EXPECTED_API_KEY}")

    try:
        mcp_server = create_server(dida_auth)
        print("\n服务器对象已创建。请根据 fastmcp 文档运行服务器。")
    except Exception as e:
         print(f"启动服务器时出错: {e}")
