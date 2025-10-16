#!/usr/bin/env python3
"""
Multimodal ML Platform - Demo Launcher / 多模态机器学习平台 - 演示启动脚本
"""

import subprocess
import sys
import os
import webbrowser
import time
import threading

def check_requirements():
    """Check required packages / 检查依赖包"""
    try:
        import flask
        import flask_cors
        import pandas
        print("✅ All dependencies are installed / 所有依赖包已安装")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e} / 缺少依赖包: {e}")
        print("Run: pip install -r requirements.txt / 请运行: pip install -r requirements.txt")
        return False

def start_api_server():
    """Start API server / 启动API服务器"""
    print("🚀 Starting API server... / 启动API服务器...")
    try:
        subprocess.run([sys.executable, "api_server.py"], check=True)
    except KeyboardInterrupt:
        print("\n🛑 API server stopped / API服务器已停止")
    except Exception as e:
        print(f"❌ Failed to start API server: {e} / 启动API服务器失败: {e}")

def open_browser():
    """Open browser / 打开浏览器"""
    time.sleep(2)  # Wait for server / 等待服务器启动
    print("🌐 Opening browser... / 打开浏览器...")
    webbrowser.open("group_project3.html")

def main():
    print("=" * 60)
    print("🔬 Multimodal ML Platform - Demo / 多模态机器学习平台 - 演示系统")
    print("=" * 60)
    
    # Check dependencies / 检查依赖
    if not check_requirements():
        return
    
    # Check required files / 检查文件
    required_files = ["api_server.py", "group_project3.html", "requirements.txt"]
    for file in required_files:
        if not os.path.exists(file):
            print(f"❌ Missing file: {file} / 缺少文件: {file}")
            return
    
    print("✅ All files present / 所有文件检查完成")
    print("\n📋 Instructions / 使用说明:")
    print("1. API server will start at http://localhost:5000 / API服务器将在 http://localhost:5000 启动")
    print("2. UI will open in your default browser / 前端界面将在浏览器中自动打开")
    print("3. Press Ctrl+C to stop / 按 Ctrl+C 停止服务器")
    print("\n🎯 Demo Features / 功能演示:")
    print("- Dataset upload & preview / 数据集上传和预览")
    print("- Pre-processing / 数据预处理")
    print("- Training with live progress / 模型训练（带实时进度）")
    print("- Inference / 模型推理")
    print("- Multimodal fusion / 多模态融合")
    print("=" * 60)
    
    # Start browser thread / 启动浏览器线程
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Start API server / 启动API服务器
    start_api_server()

if __name__ == "__main__":
    main()
