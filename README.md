# RAG 文档知识库问答系统

基于 FastAPI 和 Chroma 的个人学习项目，目标是对 PDF/TXT 文档进行检索与问答，并返回来源引用。

> 当前状态：MVP 开发中，尚未完成。

## 项目目标

- 上传 PDF/TXT 文档
- 解析文档并进行文本切片
- 使用 Embedding 将文本转换为向量
- 存入 Chroma 向量数据库
- 根据用户问题检索 Top-K 相关片段
- 调用在线大模型 API 生成回答
- 返回文件、页码或原文片段作为来源

## 技术栈

- Python
- FastAPI
- Chroma
- Embedding
- 在线大模型 API
- Git / GitHub

## 架构流程

文档上传 → 文档解析 → 文本切片 → Embedding → Chroma 向量入库

用户问题 → 问题向量化 → 检索 Top-K 相关片段 → 组装 Prompt → 调用在线模型 → 返回答案和来源

## 当前进度

- [x] 创建 GitHub 仓库和 README
- [ ] FastAPI 基础结构
- [ ] TXT 文档读取与切片
- [ ] PDF 文档读取
- [ ] Chroma 入库与检索
- [ ] 调用在线大模型 API
- [ ] 返回来源引用
- [ ] 项目演示

## 运行方式

待项目基础结构完成后补充。

## 安全说明

API Key 仅保存在本地 `.env` 文件中，不提交到 GitHub。
