# 部署到 Vercel 指南

本指南将帮助你将 HEIC 转换器 Flask 应用部署到 Vercel。

## 前置要求

1. GitHub 账号
2. Vercel 账号（可用 GitHub 登录）
3. 本地已安装 Git

## 部署步骤

### 1. 推送代码到 GitHub

```bash
# 初始化 Git 仓库
git init
git add .
git commit -m "Initial commit"

# 创建 GitHub 仓库并推送
# 在 GitHub 上创建新仓库（不要初始化 README）
git remote add origin https://github.com/你的用户名/仓库名.git
git branch -M main
git push -u origin main
```

### 2. 在 Vercel 部署

1. 访问 [vercel.com](https://vercel.com)
2. 使用 GitHub 登录
3. 点击 "New Project"
4. 选择你刚创建的 GitHub 仓库
5. 配置项目：
   - **Framework Preset**: 选择 "Other"
   - **Build Command**: 留空（Vercel 会自动检测）
   - **Output Directory**: 留空
   - **Install Command**: `pip install -r requirements.txt`
6. 点击 "Deploy"

### 3. 环境变量（可选）

在 Vercel 项目设置中，你可以添加环境变量：

- `FLASK_ENV`: `production`（生产环境）
- `PYTHON_VERSION`: `3.9`（确保 Python 版本匹配）

## 项目配置说明

### 关键文件

1. **vercel.json** - Vercel 配置文件
2. **api/index.py** - Serverless Function 入口点
3. **requirements.txt** - Python 依赖（已添加 serverless-wsgi）

### 文件存储

由于 Vercel 是无服务器环境，文件上传使用 `/tmp` 临时目录：
- 上传文件存储在 `/tmp/heic_converter/uploads`
- 转换文件存储在 `/tmp/heic_converter/converted`
- 文件在函数执行期间有效，不会持久化

## 重要限制

### 1. HEIC 转换依赖问题
**重要警告**：`pyheif` 需要 `libheif` 系统库，Vercel 的 Serverless Functions 可能**不包含**此库。

转换可能失败，解决方法：
- 使用客户端 JavaScript 转换库
- 改用支持 HEIC 的第三方 API
- 考虑其他托管平台（如 Railway、Heroku）可安装系统依赖

### 2. 文件大小限制
- Vercel Serverless Functions 请求体限制：~10MB
- 代码中已设置为 16MB，可能需要调整为 10MB

### 3. 执行超时
- Vercel Hobby 计划：10 秒（API 路由）/ 60 秒（Serverless Functions）
- 大文件转换可能超时

### 4. 临时存储
- `/tmp` 目录最大 512MB
- 文件不会在请求间持久化
- 自动清理机制仍然有效

## 测试部署

部署后访问：
```
https://你的项目名.vercel.app
```

上传 HEIC 文件测试转换功能。

## 故障排除

### 1. 构建失败
- 检查 `requirements.txt` 格式
- 查看 Vercel 构建日志
- 可能需要降低 `pyheif` 版本或移除

### 2. 运行时错误
- 查看 Vercel 函数日志
- 检查 `/tmp` 目录权限
- 确认 Python 版本

### 3. 转换失败
- 可能是 `libheif` 缺失
- 尝试使用其他转换方法（需本地安装）

## 替代方案建议

如果 Vercel 无法满足需求，考虑：

1. **Railway** - 支持系统依赖，易于部署 Python 应用
2. **Heroku** - 传统 PaaS，支持完整 Python 环境
3. **PythonAnywhere** - 专门的 Python 托管
4. **Google Cloud Run** / **AWS App Runner** - 容器化部署

## Railway 部署指南

### 1. 前置要求
1. Railway 账号（可用 GitHub 登录）
2. GitHub 仓库已准备就绪

### 2. 项目配置
已为你配置好以下文件：
- `railway.json` - Railway 配置文件（自动安装系统依赖）
- `Procfile` - 进程定义文件
- `runtime.txt` - Python 版本指定
- `requirements.txt` - 已添加 gunicorn

### 3. 部署步骤
1. 访问 [railway.app](https://railway.app)
2. 使用 GitHub 登录
3. 点击 "New Project" → "Deploy from GitHub repo"
4. 选择你的仓库（AllenGu93/HEIC2Other）
5. Railway 会自动检测配置并开始部署
6. 等待构建完成（约 2-5 分钟）

### 4. 系统依赖
Railway 会自动安装以下系统包：
- `libheif-dev` - HEIC 解码库
- `libheif-examples` - heif-convert 工具
- `imagemagick` - ImageMagick 转换工具

### 5. 访问地址
部署完成后，Railway 会提供一个随机域名：
```
https://你的项目名.up.railway.app
```

### 6. 自定义域名（可选）
在 Railway 项目设置中可绑定自定义域名。

### 7. 环境变量
在 Railway 项目设置中可添加环境变量：
- `FLASK_ENV`: `production`
- `PORT`: 自动设置（无需手动配置）

### 8. 监控和日志
Railway 提供实时日志和监控面板。

## 相关链接

- [Vercel Python Runtime](https://vercel.com/docs/concepts/functions/serverless-functions/runtimes/python)
- [serverless-wsgi 文档](https://github.com/logandk/serverless-wsgi)
- [Flask 部署指南](https://flask.palletsprojects.com/en/2.3.x/deploying/)
- [Railway Documentation](https://docs.railway.app/)

## 更新记录

- 2026-04-03: 初始版本，适配 Vercel 部署
- 2026-04-03: 添加 Railway 部署配置和指南