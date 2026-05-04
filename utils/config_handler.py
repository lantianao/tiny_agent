"""
This module is responsible for loading configuration settings from YAML files.
It provides easy access to configuration parameters for different parts of the
application, such as RAG, ChromaDB, prompts, and agent settings.
---
该模块负责从YAML文件加载配置设置。
它为应用程序的不同部分（如RAG、ChromaDB、提示和代理设置）
提供了对配置参数的便捷访问。
"""
import yaml
from utils.path_tool import get_abs_path


def load_rag_config(config_path: str = get_abs_path("config/rag.yml"), encoding: str = "utf-8") -> dict:
    """
    Loads the RAG (Retrieval-Augmented Generation) configuration from a YAML file.

    :param config_path: The path to the RAG configuration file.
    :param encoding: The file encoding to use.
    :return: A dictionary containing the RAG configuration.
    ---
    从YAML文件加载RAG（检索增强生成）配置。

    :param config_path: RAG配置文件的路径。
    :param encoding: 要使用的文件编码。
    :return: 包含RAG配置的字典。
    """
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)


def load_chroma_config(config_path: str = get_abs_path("config/chroma.yml"), encoding: str = "utf-8") -> dict:
    """
    Loads the ChromaDB configuration from a YAML file.

    :param config_path: The path to the ChromaDB configuration file.
    :param encoding: The file encoding to use.
    :return: A dictionary containing the ChromaDB configuration.
    ---
    从YAML文件加载ChromaDB配置。

    :param config_path: ChromaDB配置文件的路径。
    :param encoding: 要使用的文件编码。
    :return: 包含ChromaDB配置的字典。
    """
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)


def load_prompts_config(config_path: str = get_abs_path("config/prompts.yml"), encoding: str = "utf-8") -> dict:
    """
    Loads the prompts configuration from a YAML file. This file should contain
    paths to different prompt templates.

    :param config_path: The path to the prompts configuration file.
    :param encoding: The file encoding to use.
    :return: A dictionary containing the prompts configuration.
    ---
    从YAML文件加载提示配置。该文件应包含
    到不同提示模板的路径。

    :param config_path: 提示配置文件的路径。
    :param encoding: 要使用的文件编码。
    :return: 包含提示配置的字典。
    """
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)


def load_agent_config(config_path: str = get_abs_path("config/agent.yml"), encoding: str = "utf-8") -> dict:
    """
    Loads the agent's main configuration from a YAML file.

    :param config_path: The path to the agent configuration file.
    :param encoding: The file encoding to use.
    :return: A dictionary containing the agent's configuration.
    ---
    从YAML文件加载代理的主配置。

    :param config_path: 代理配置文件的路径。
    :param encoding: 要使用的文件编码。
    :return: 包含代理配置的字典。
    """
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)


# Load configurations at module import time for easy access from other modules.
# 在模块导入时加载配置，以便从其他模块轻松访问。
rag_conf = load_rag_config()
chroma_conf = load_chroma_config()
prompts_conf = load_prompts_config()
agent_conf = load_agent_config()


if __name__ == '__main__':
    # Example usage: print the chat model name from the RAG config
    # 用法示例：从RAG配置中打印聊天模型名称
    print(rag_conf["chat_model_name"])
