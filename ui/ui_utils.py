# UI 实用工具：图标、消息框
import html

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMessageBox


def icon(name):
    """加载图标（当前返回空图标，可扩展为真实图标文件）"""
    return QIcon()


def plain_rich_text(value):
    """
    将外部文本（表格标题、单元格内容等）转为按字面显示的富文本。

    Qt 会自动把形似 HTML 的提示/弹窗文本当富文本渲染，其中的 <img> 可触发
    本地或 UNC 路径访问，因此外部数据展示前必须转义。
    """
    escaped = html.escape(str(value)).replace("\n", "<br>")
    return f"<qt>{escaped}</qt>"


def info(parent, title, message):
    """显示信息对话框"""
    QMessageBox.information(parent, title, message)


def error(parent, title, message):
    """显示错误对话框"""
    QMessageBox.critical(parent, title, message)


def confirm(parent, title, message):
    """显示确认对话框，返回 True/False"""
    reply = QMessageBox.question(
        parent, title, message,
        QMessageBox.Yes | QMessageBox.No,
        QMessageBox.No
    )
    return reply == QMessageBox.Yes
