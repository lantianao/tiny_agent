"""
This module sets up a centralized logging system for the application.
It configures a logger that can write to both the console and a log file,
with customizable log levels for each.
---
该模块为应用程序设置了一个集中的日志系统。
它配置了一个可以同时写入控制台和日志文件的记录器，
并为每个输出提供了可自定义的日志级别。
"""
import logging
import os
from datetime import datetime
from utils.path_tool import get_abs_path

# Define the root directory for storing log files.
# 定义存储日志文件的根目录。
LOG_ROOT = get_abs_path("logs")

# Ensure the log directory exists.
# 确保日志目录存在。
os.makedirs(LOG_ROOT, exist_ok=True)

# Define the default format for log messages.
# 定义日志消息的默认格式。
# Format: Timestamp - Logger Name - Log Level - Filename:Line Number - Message
# 格式：时间戳 - 记录器名称 - 日志级别 - 文件名:行号 - 消息
DEFAULT_LOG_FORMAT = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'
)


def get_logger(
        name: str = "agent",
        console_level: int = logging.INFO,
        file_level: int = logging.DEBUG,
        log_file: str | None = None,
) -> logging.Logger:
    """
    Configures and returns a logger instance.

    This function creates a logger with a specified name and sets up handlers
    for console and file output. It avoids adding duplicate handlers if the
    logger has already been configured.

    :param name: The name of the logger.
    :param console_level: The logging level for console output.
    :param file_level: The logging level for file output.
    :param log_file: The path to the log file. If None, a default path is generated.
    :return: A configured logging.Logger instance.
    ---
    配置并返回一个记录器实例。

    此函数创建一个具有指定名称的记录器，并为控制台和文件输出设置处理器。
    如果记录器已经配置过，它会避免重复添加处理器。

    :param name: 记录器的名称。
    :param console_level: 控制台输出的日志级别。
    :param file_level: 文件输出的日志级别。
    :param log_file: 日志文件的路径。如果为None，则会生成默认路径。
    :return: 一个配置好的 logging.Logger 实例。
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)  # Set the lowest level to capture all messages. / 设置最低级别以捕获所有消息。

    # Avoid adding handlers multiple times to the same logger instance.
    # 避免向同一个记录器实例多次添加处理器。
    if logger.handlers:
        return logger

    # Console Handler: for printing logs to the standard output.
    # 控制台处理器：用于将日志打印到标准输出。
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(console_handler)

    # File Handler: for writing logs to a file.
    # 文件处理器：用于将日志写入文件。
    if not log_file:
        # Generate a default log file name based on the logger name and current date.
        # 根据记录器名称和当前日期生成默认的日志文件名。
        log_file = os.path.join(LOG_ROOT, f"{name}_{datetime.now().strftime('%Y%m%d')}.log")

    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(file_handler)

    return logger


# A pre-configured logger instance for easy import and use across the application.
# 一个预先配置好的记录器实例，便于在整个应用程序中导入和使用。
logger = get_logger()


if __name__ == '__main__':
    # Example usage of the logger.
    # 记录器用法示例。
    logger.info("This is an info log.")
    logger.error("This is an error log.")
    logger.warning("This is a warning log.")
    logger.debug("This is a debug log.")
