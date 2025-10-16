# 🔬 Multimodal Machine Learning Platform / 多模态机器学习平台

A modern multimodal ML platform supporting dataset management, model training, inference, and multimodal fusion.
一个现代化的多模态机器学习平台，支持数据集管理、模型训练、推理和多模态融合。

## ✨ Features / 功能特性

- 📂 **Dataset Management**: CSV/Parquet uploads, data preview
  - **数据集管理**: 支持 CSV/Parquet 文件上传，数据预览
- ⚙️ **Pre-processing**: Multiple steps (tiling, normalization, feature extraction)
  - **数据预处理**: 多种预处理步骤（切片、标准化、特征提取等）
- 🧪 **Model Training**: Multiple architectures, live progress
  - **模型训练**: 支持多种模型架构，实时训练进度监控
- ⚡ **Inference**: Fast inference and results display
  - **模型推理**: 快速模型推理和结果展示
- ➕ **Multimodal Fusion**: Concat, attention, MoE, etc.
  - **多模态融合**: 支持多种融合策略（拼接、注意力、MoE 等）
- 🎨 **Modern UI**: Dark theme, responsive, notifications
  - **现代化 UI**: 暗色主题，响应式设计，实时通知系统

## 🚀 Quick Start / 快速开始

### 1) Install Dependencies / 安装依赖

```bash
pip install -r requirements.txt
```

### 2) Start the Demo / 启动演示系统

```bash
python start_demo.py
```

Or start manually / 或者手动启动：

```bash
# Start API server / 启动 API 服务器
python api_server.py

# Open UI in browser / 在浏览器中打开
open group_project3.html
```

### 3) Access / 访问系统

- Frontend: `group_project3.html`
  - 前端界面: `group_project3.html`
- API Server: `http://localhost:5000`
  - API 服务器: `http://localhost:5000`
- API Status: `http://localhost:5000/api/status`
  - API 状态: `http://localhost:5000/api/status`

## 📁 Project Structure / 文件结构

```
├── group_project3.html    # Main frontend / 主前端界面
├── api_server.py          # Flask API server / Flask API 服务器
├── start_demo.py          # Demo launcher / 演示启动脚本
├── requirements.txt       # Python deps / Python 依赖
└── README.md              # Documentation / 说明文档
```

## 🔧 API Endpoints / API 接口

### Dataset / 数据集管理
- `POST /api/upload` - Upload dataset / 上传数据集
- `GET /api/preview` - Preview data / 数据预览
- `GET /api/datasets` - List datasets / 列出所有数据集

### Training / 模型训练
- `POST /api/train` - Start training / 启动训练
- `GET /api/train/status/<id>` - Training status / 获取训练状态
- `GET /api/experiments` - List experiments / 列出所有实验

### Others / 其他功能
- `POST /api/preprocess` - Pre-processing / 数据预处理
- `POST /api/infer` - Inference / 模型推理
- `POST /api/fusion` - Multimodal fusion / 多模态融合
- `GET /api/status` - System status / 系统状态

## 🎯 Demo Flow / 使用演示

1. **Upload dataset**: Drag CSV/Parquet into upload area
   - **数据集上传**: 拖拽 CSV/Parquet 文件到上传区域
2. **Preview**: Click "Preview" to view the table
   - **数据预览**: 点击 "Preview" 查看数据表格
3. **Pre-process**: Choose dataset and step, click "Run"
   - **预处理**: 选择数据集与步骤，点击 "Run"
4. **Train**: Configure parameters, start training, watch progress
   - **模型训练**: 配置参数，启动训练，观察实时进度
5. **Infer**: Select model and checkpoint, run inference
   - **模型推理**: 选择模型与权重，运行推理
6. **Fusion**: Choose strategy and modalities, run
   - **多模态融合**: 配置融合策略与模态，执行

## 🛠️ Tech Stack / 技术栈

- **Frontend**: HTML5, CSS3, JavaScript (ES6+), Chart.js
  - **前端**: HTML5, CSS3, JavaScript (ES6+), Chart.js
- **Backend**: Python, Flask, Flask-CORS
  - **后端**: Python, Flask, Flask-CORS
- **Data**: Pandas, NumPy
  - **数据处理**: Pandas, NumPy
- **UI/UX**: Dark theme, responsive layout
  - **UI 设计**: 现代化暗色主题，响应式布局

## 📝 Notes / 注意事项

- This is a demo system using mock data
  - 这是一个演示系统，使用模拟数据
- For production, connect to a real ML backend
  - 实际部署时需要连接真实的机器学习后端
- Supported formats: CSV, Parquet
  - 支持的文件格式：CSV, Parquet
- Recommended browsers: Chrome, Firefox, Safari, Edge
  - 建议使用现代浏览器（Chrome, Firefox, Safari, Edge）

## 🔄 Next Steps / 后续开发

When integrating a real API, please:
当获得真实 API 后，需要：

1. Update `API_BASE_URL` configuration / 更新 `API_BASE_URL` 配置
2. Align request/response schema / 调整请求/响应格式
3. Add authentication / 添加认证机制
4. Improve error handling / 优化错误处理
5. Support more data formats / 添加更多数据格式支持

## 📞 Support / 支持

If you encounter issues, verify:
如有问题，请检查：
1. Python version >= 3.7 / Python 版本 >= 3.7
2. All dependencies installed / 所有依赖包已安装
3. Port 5000 available / 端口 5000 未被占用
4. Browser supports modern JS / 浏览器支持现代 JavaScript 特性
