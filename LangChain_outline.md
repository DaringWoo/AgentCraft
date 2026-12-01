# LangChain 工程化知识大纲

## 工程师快速复习模式

- 以知识体系为主线，快速恢复记忆。
- 每个知识点只讲核心作用、关键 API、典型用法。
- 重点放在实际项目中怎么选型、怎么组合、怎么处理异常。
- 少讲理论，多讲工程实践。

每个知识模块只需要回答四个问题：
1. 是什么？ —— 快速恢复概念。
2. 核心 API 是什么？ —— 回忆使用方法。
3. 工程中怎么用？ —— 结合真实项目。
4. 有什么坑？ —— 关注边界、异常和设计取舍。

## LangChain 知识体系

从基础组件到生产级 AI 应用
01. 核心抽象层

Runnable、LCEL、Prompt、Model、Output Parser

02. 模型与工具集成

Chat Models、Embeddings、Tools、Structured Output

03. 数据处理与 RAG

Document、Loader、Splitter、Retriever、Vector Store

04. Agent 与执行机制

Tool Calling、Agent、Middleware、Human-in-the-loop

05. 运行与状态管理

Streaming、Batch、Async、Memory、Session

06. 工程化与生产部署

LangSmith、Tracing、Evaluation、测试、异常处理、部署

## 第一部分：核心抽象层

这是 LangChain 最重要的基础，重点回忆组件如何组合。
知识点	重点回忆	工程应用
Runnable	统一组件抽象	组件标准化
RunnableSequence	顺序执行	链式编排
RunnableParallel	并行执行	多路任务
RunnablePassthrough	输入透传	保留上下文
RunnableLambda	自定义函数	接入业务逻辑
RunnableBranch	条件分支	动态路由
LCEL	\| 管道语法	组合工作流
PromptTemplate	提示词模板	Prompt 管理
ChatPromptTemplate	消息模板	对话构造
Output Parser	输出解析	结构化数据

### 工程重点

- 如何设计可复用的 Chain？
- 如何传递多个输入变量？
- 如何处理链式调用中的异常？
- 如何实现流式输出？
- 什么时候使用 Runnable，什么时候直接写 Python 函数？

## 第二部分：模型与工具集成

知识点	重点回忆	工程应用
ChatModel	模型调用接口	统一模型接入
Embeddings	文本向量化	RAG
Model Parameters	temperature、max_tokens 等	模型调优
Tool Calling	模型调用工具	外部能力扩展
Structured Output	Pydantic 结构化输出	业务数据提取
Model Fallback	模型降级	高可用
Model Routing	模型路由	成本优化

### 工程重点

- 多模型供应商如何统一封装？
- 如何实现模型降级？
- 如何限制模型只能使用指定工具？
- 如何校验模型输出？
- 模型超时、限流、重试怎么处理？

## 第三部分：数据处理与 RAG

这是 LangChain 在知识库项目中的核心应用。
知识点	重点回忆	工程应用
Document	文档数据结构	统一数据载体
Document Loader	文档加载	数据接入
Text Splitter	文本切块	Chunking
Metadata	文档元数据	过滤与追踪
Embeddings	向量化	语义检索
VectorStore	向量存储抽象	向量数据库
Retriever	检索器	检索策略
MultiQueryRetriever	多查询检索	提高召回
EnsembleRetriever	混合检索	BM25 + Dense
Contextual Compression	上下文压缩	降低噪声
Reranker	重排序	提高相关性

### 工程重点

1. 文档加载、清洗、切块、向量化的完整流水线。
2. 如何设计 Metadata Schema？
3. 如何实现 BM25 + Dense 混合检索？
4. 如何实现 Rerank？
5. 如何处理增量更新和文档删除？
6. 如何评估 RAG 的 Recall、MRR、NDCG？
7. 如何把 LangChain 与 Milvus、Qdrant 集成？

## 第四部分：Agent 与执行机制

从固定流程转向模型动态决策。
知识点	重点回忆	工程应用
Agent	自主决策执行	动态任务处理
Tool	工具定义	业务能力封装
Tool Calling	工具调用机制	外部系统交互
Agent Loop	决策执行循环	多步任务
Middleware	中间件机制	横切逻辑
Human-in-the-loop	人工介入	审批机制
Structured Output	结构化 Agent 输出	结果交付

### 工程重点

- Agent 和 Chain 的边界是什么？
- 如何设计 Tool 的输入输出？
- 如何控制工具权限？
- 如何防止 Agent 无限循环？
- 如何设置最大执行步数？
- 如何实现人工审批？
- Agent 的状态如何持久化？

## 第五部分：运行机制与状态管理

知识点	重点回忆	工程应用
invoke	单次调用	同步执行
ainvoke	异步调用	高并发
batch	批量调用	批处理
stream	流式执行	实时响应
astream	异步流式执行	异步服务
Message History	对话历史	多轮对话
Session ID	会话标识	用户隔离
Checkpoint	状态保存	恢复执行

### 工程重点

- FastAPI 如何封装 LangChain？
- 如何实现 SSE 流式透传？
- 如何隔离不同用户的会话？
- Redis / PostgreSQL 如何持久化状态？
- 如何处理任务中断和恢复？

## 第六部分：工程化与生产部署

知识点	工程价值
LangSmith Tracing	调用链追踪
LangSmith Evaluation	效果评估
Dataset	测试数据集管理
Prompt Management	提示词版本管理
Unit Testing	单元测试
Integration Testing	集成测试
Retry	失败重试
Timeout	超时控制
Rate Limiting	请求限流
Caching	缓存
Observability	可观测性
Deployment	服务部署

### 工程重点

- 如何定位一次 RAG 请求的性能瓶颈？
- 如何追踪每次模型调用的 Token 和成本？
- 如何建立自动化评测体系？
- 如何实现日志、追踪、指标三位一体？
- 如何设计生产级 AI 服务架构？