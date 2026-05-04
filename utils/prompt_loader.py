"""
This module handles the loading of various prompt templates from files.
It reads file paths from the configuration and loads the corresponding
prompt strings.
---
该模块负责从文件加载各种提示模板。
它从配置中读取文件路径，并加载相应的提示字符串。
"""
from utils.config_handler import prompts_conf
from utils.path_tool import get_abs_path
from utils.logger_handler import logger


def load_system_prompts() -> str:
    """
    Loads the main system prompt from the file specified in the configuration.

    The system prompt typically defines the overall behavior and personality
    of the AI agent.

    :return: The system prompt as a string.
    :raises KeyError: If the 'main_prompt_path' is not found in the config.
    :raises Exception: If the file cannot be read.
    ---
    从配置文件中指定的文件加载主系统提示。

    系统提示通常定义了AI代理的整体行为和个性。

    :return: 系统提示字符串。
    :raises KeyError: 如果在配置中找不到 'main_prompt_path'。
    :raises Exception: 如果文件无法读取。
    """
    try:
        system_prompt_path = get_abs_path(prompts_conf["main_prompt_path"])
    except KeyError as e:
        logger.error("[load_system_prompts] 'main_prompt_path' not found in YAML config.")
        raise e

    try:
        with open(system_prompt_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        logger.error(f"[load_system_prompts] Error reading system prompt file: {e}")
        raise e


def load_rag_prompts() -> str:
    """
    Loads the RAG (Retrieval-Augmented Generation) summarization prompt.

    This prompt is used to guide the model in summarizing the content retrieved
    from the knowledge base.

    :return: The RAG summarization prompt as a string.
    :raises KeyError: If 'rag_summarize_prompt_path' is not in the config.
    :raises Exception: If the file cannot be read.
    ---
    加载RAG（检索增强生成）摘要提示。

    此提示用于指导模型总结从知识库中检索到的内容。

    :return: RAG摘要提示字符串。
    :raises KeyError: 如果在配置中找不到 'rag_summarize_prompt_path'。
    :raises Exception: 如果文件无法读取。
    """
    try:
        rag_prompt_path = get_abs_path(prompts_conf["rag_summarize_prompt_path"])
    except KeyError as e:
        logger.error("[load_rag_prompts] 'rag_summarize_prompt_path' not found in YAML config.")
        raise e

    try:
        with open(rag_prompt_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        logger.error(f"[load_rag_prompts] Error reading RAG summary prompt file: {e}")
        raise e


def load_report_prompts() -> str:
    """
    Loads the report generation prompt.

    This prompt guides the AI in generating a structured report based on the
    processed information.

    :return: The report generation prompt as a string.
    :raises KeyError: If 'report_prompt_path' is not found in the config.
    :raises Exception: If the file cannot be read.
    ---
    加载报告生成提示。

    此提示指导AI根据已处理的信息生成结构化报告。

    :return: 报告生成提示字符串。
    :raises KeyError: 如果在配置中找不到 'report_prompt_path'。
    :raises Exception: 如果文件无法读取。
    """
    try:
        report_prompt_path = get_abs_path(prompts_conf["report_prompt_path"])
    except KeyError as e:
        logger.error("[load_report_prompts] 'report_prompt_path' not found in YAML config.")
        raise e

    try:
        with open(report_prompt_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        logger.error(f"[load_report_prompts] Error reading report generation prompt file: {e}")
        raise e


if __name__ == '__main__':
    # Example usage: print the report generation prompt
    # 用法示例：打印报告生成提示
    print(load_report_prompts())
