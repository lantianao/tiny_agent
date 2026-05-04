"""
This module provides utility functions for file handling, including
calculating file hashes and loading documents of various formats.
---
该模块提供用于文件处理的实用函数，包括
计算文件哈希值和加载各种格式的文档。
"""
import os
import hashlib
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader, TextLoader


def get_file_md5_hex(filepath: str) -> str | None:
    """
    Calculates the MD5 hash of a file and returns it as a hexadecimal string.

    This is useful for checking file integrity or detecting changes.

    :param filepath: The absolute path to the file.
    :return: The MD5 hash as a hex string, or None if an error occurs.
    ---
    计算文件的MD5哈希值并以十六进制字符串形式返回。

    这对于检查文件完整性或检测文件变动很有用。

    :param filepath: 文件的绝对路径。
    :return: MD5哈希值的十六进制字符串，如果发生错误则返回None。
    """
    if not os.path.exists(filepath):
        logger.error(f"[MD5 Calculation] File not found: {filepath}")
        return None

    if not os.path.isfile(filepath):
        logger.error(f"[MD5 Calculation] Path is not a file: {filepath}")
        return None

    md5_obj = hashlib.md5()
    chunk_size = 4096  # Process file in 4KB chunks to handle large files / 以4KB的块处理文件以应对大文件

    try:
        with open(filepath, "rb") as f:  # Must read in binary mode / 必须以二进制模式读取
            while chunk := f.read(chunk_size):
                md5_obj.update(chunk)
        return md5_obj.hexdigest()
    except Exception as e:
        logger.error(f"Failed to calculate MD5 for {filepath}: {e}")
        return None


def listdir_with_allowed_type(path: str, allowed_types: tuple[str]) -> tuple[str]:
    """
    Lists files in a directory that match a set of allowed file extensions.

    :param path: The absolute path to the directory.
    :param allowed_types: A tuple of allowed file extensions (e.g., ('.txt', '.pdf')).
    :return: A tuple of absolute paths for the matching files.
    ---
    列出目录中与一组允许的文件扩展名匹配的文件。

    :param path: 目录的绝对路径。
    :param allowed_types: 允许的文件扩展名元组（例如 ('.txt', '.pdf')）。
    :return: 匹配文件的绝对路径元组。
    """
    files = []
    if not os.path.isdir(path):
        logger.error(f"[listdir_with_allowed_type] Path is not a directory: {path}")
        return tuple(files)

    for f in os.listdir(path):
        if f.endswith(allowed_types):
            files.append(os.path.join(path, f))

    return tuple(files)


def pdf_loader(filepath: str, passwd: str | None = None) -> list[Document]:
    """
    Loads a PDF file and returns its content as a list of Document objects.

    Uses the PyPDFLoader from the langchain_community library.

    :param filepath: The absolute path to the PDF file.
    :param passwd: The password for the PDF, if it's encrypted.
    :return: A list of Document objects, each representing a page.
    ---
    加载PDF文件并将其内容作为Document对象列表返回。

    使用langchain_community库中的PyPDFLoader。

    :param filepath: PDF文件的绝对路径。
    :param passwd: PDF的密码（如果已加密）。
    :return: Document对象列表，每个对象代表一页。
    """
    return PyPDFLoader(filepath, password=passwd).load()


def txt_loader(filepath: str) -> list[Document]:
    """
    Loads a text file and returns its content as a list of Document objects.

    Uses the TextLoader from the langchain_community library.

    :param filepath: The absolute path to the text file.
    :return: A list containing a single Document object with the file's content.
    ---
    加载文本文件并将其内容作为Document对象列表返回。

    使用langchain_community库中的TextLoader。

    :param filepath: 文本文件的绝对路径。
    :return: 包含单个Document对象的列表，该对象包含文件内容。
    """
    return TextLoader(filepath, encoding="utf-8").load()
