import sys
import os

# 添加项目根目录到 Python 路径
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)  # 上级目录
if project_root not in sys.path:
    sys.path.insert(0, project_root)