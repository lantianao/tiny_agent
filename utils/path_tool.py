"""
This module provides utility functions for handling file paths within the project.
It ensures that all parts of the project can resolve paths consistently,
regardless of where the scripts are executed from.
---
该模块提供用于处理项目内文件路径的实用函数。
它确保项目的所有部分都能一致地解析路径，
无论脚本从何处执行。
"""
import os


def get_project_root() -> str:
    """
    Retrieves the absolute path to the project's root directory.

    This function is crucial for creating absolute paths from relative paths,
    which is a best practice for making applications portable and avoiding
    path-related issues.

    :return: A string representing the absolute path to the project root.
    ---
    获取项目根目录的绝对路径。

    这个函数对于从相对路径创建绝对路径至关重要，
    这是使应用程序可移植并避免路径相关问题的最佳实践。

    :return: 一个表示项目根目录绝对路径的字符串。
    """
    # Get the absolute path of the current file (path_tool.py)
    # 获取当前文件（path_tool.py）的绝对路径
    current_file = os.path.abspath(__file__)
    # Get the directory containing the current file (the 'utils' directory)
    # 获取包含当前文件的目录（'utils'目录）
    current_dir = os.path.dirname(current_file)
    # Get the parent directory of the 'utils' directory, which is the project root
    # 获取'utils'目录的父目录，即项目根目录
    project_root = os.path.dirname(current_dir)

    return project_root


def get_abs_path(relative_path: str) -> str:
    """
    Converts a relative path within the project to an absolute path.

    This function takes a path relative to the project root and returns its
    corresponding absolute path.

    :param relative_path: The relative path from the project root.
    :return: The absolute path.
    ---
    将项目内的相对路径转换为绝对路径。

    此函数接受一个相对于项目根目录的路径，并返回其
    对应的绝对路径。

    :param relative_path: 从项目根目录开始的相对路径。
    :return: 绝对路径。
    """
    project_root = get_project_root()
    # Join the project root with the relative path to form the absolute path
    # 将项目根目录与相对路径结合，形成绝对路径
    return os.path.join(project_root, relative_path)


if __name__ == '__main__':
    # Example usage: print the absolute path of 'config/config.txt'
    # 用法示例：打印 'config/config.txt' 的绝对路径
    print(get_abs_path("config/config.txt"))
