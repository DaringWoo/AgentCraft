# LangGraph 工程师快速复习大纲

**复习原则：**

- 以知识体系为主线，快速恢复记忆。
- 每个知识点只讲核心作用、关键 API、典型用法。
- 重点关注真实项目中的选型、组合与异常处理。
- 少讲理论，多讲工程实践。

每个知识模块统一回答四个问题：

1.  **是什么？** ------ 快速恢复概念。
2.  **核心 API 是什么？** ------ 回忆使用方法。
3.  **工程中怎么用？** ------ 结合真实项目。
4.  **有什么坑？** ------ 关注边界、异常和设计取舍。

------------------------------------------------------------------------

## 第一章：核心架构与图构建

**目标：** 快速恢复 LangGraph 的整体编程模型，能够独立构建工作流。

| 知识点 | 复习重点 |
| --- | --- |
| LangGraph 定位 | 与 LangChain 的职责区别 |
| Graph API | 图式工作流的构建方式 |
| StateGraph | 图构建器及其职责 |
| State | 节点共享的状态结构 |
| Node | 节点定义、输入输出 |
| Edge | 节点之间的执行关系 |
| START / END | 图的入口与出口 |
| compile | 图编译与运行前准备 |
| invoke / stream | 同步调用与流式调用 |
| Graph Visualization | 图结构可视化 |

**工程重点：**

- 什么场景使用 LangGraph，而不是 LCEL？
- 什么场景适合 Graph API？
- 节点应该如何拆分？
- 如何设计清晰的工作流边界？

## 第二章：状态管理与数据流转

**目标：** 理解复杂工作流中数据如何传递、更新和合并。

| 知识点 | 复习重点 |
| --- | --- |
| TypedDict | 声明 State 结构 |
| Pydantic | 数据校验与结构化状态 |
| State 更新 | 节点返回部分状态 |
| Reducer | 状态合并规则 |
| Annotated | 为字段声明 Reducer |
| operator.add | 列表累加 |
| MessagesState | 消息状态管理 |
| add_messages | 消息追加、更新 |
| Overwrite | 覆盖状态 |
| Runtime Context | 运行时依赖与上下文 |

**工程重点：**

- State 如何设计，避免变成一个巨大的数据容器？
- 多个节点修改同一个字段怎么办？
- 普通字段与 Reducer 字段有什么区别？
- 如何传递数据库连接、配置和用户身份？
- 如何避免状态污染和并发更新冲突？

## 第三章：流程控制与执行机制

**目标：** 掌握复杂工作流中的路由、循环、并行和组合。

| 知识点 | 复习重点 |
| --- | --- |
| 普通边 | `add_edge` |
| 条件边 | `add_conditional_edges` |
| 路由函数 | 根据 State 决定下一步 |
| Command | 同时更新状态和控制路由 |
| Send | 动态任务分发 |
| 循环执行 | Graph 中的循环 |
| 并行执行 | 多节点并发 |
| Fan-out / Fan-in | 并行分发与结果汇总 |
| Subgraph | 子图复用与组合 |
| Recursion Limit | 循环执行限制 |

**工程重点：**

- 固定流程、动态流程分别使用什么？
- 条件边和 Command 怎么选？
- Send 适合什么样的动态任务？
- 并行节点如何汇总结果？
- 子图如何实现模块化？
- 如何避免无限循环和状态竞争？

## 第四章：Agent 与工具调用

**目标：** 掌握 LangGraph 中 Agent 的执行机制和工具调用链路。

| 知识点 | 复习重点 |
| --- | --- |
| Tool Calling | LLM 工具调用机制 |
| bind_tools | 工具绑定模型 |
| ToolNode | 工具执行节点 |
| tools_condition | 工具调用路由 |
| ToolMessage | 工具执行结果 |
| Agent Loop | 模型与工具循环 |
| ReAct | 思考与行动模式 |
| Retry | 工具调用重试 |
| Error Handling | 工具异常处理 |
| Model Fallback | 模型故障切换 |

**工程重点：**

- LLM 如何知道有哪些工具？
- 如何限制工具调用范围？
- 工具执行失败如何反馈给 LLM？
- 哪些错误适合重试，哪些不适合？
- 如何避免重复执行有副作用的工具？
- 如何设计超时和降级策略？

## 第五章：持久化、记忆与人在回路

**目标：** 掌握长流程运行、状态恢复和人工干预。

| 知识点 | 复习重点 |
| --- | --- |
| Checkpointer | 检查点机制 |
| Checkpoint | 状态快照 |
| Thread | 会话线程标识 |
| InMemorySaver | 内存持久化 |
| PostgresSaver | 数据库持久化 |
| Store | 跨 Thread 长期记忆 |
| 短期记忆 | Thread 内状态保存 |
| 长期记忆 | 跨会话信息存储 |
| interrupt | 中断执行 |
| Command(resume=...) | 恢复执行 |
| get_state / update_state | 状态查询与修改 |
| get_state_history | 历史状态查询 |

**工程重点：**

- Checkpoint 和业务数据库有什么区别？
- Thread ID 如何设计？
- 如何实现多轮对话？
- 如何实现跨会话记忆？
- 人工审批如何中断和恢复？
- 服务重启后如何继续执行？
- 如何处理重复恢复和并发请求？

## 第六章：多 Agent 与高级编排

**目标：** 根据业务复杂度选择合适的多 Agent 架构。

| 知识点 | 复习重点 |
| --- | --- |
| Multi-Agent | 多 Agent 协作 |
| Supervisor | 主管 Agent |
| Worker | 工作 Agent |
| Router | 任务路由 |
| Handoff | Agent 之间交接 |
| Network | 多 Agent 网络 |
| Hierarchical | 分层 Agent |
| Subagent | 子 Agent |
| Shared State | 状态共享 |

**工程重点：**

- 单 Agent 和多 Agent 怎么选？
- Supervisor 与 Router 有什么区别？
- 哪些任务适合并行分配？
- Agent 之间如何传递结果？
- 如何控制多 Agent 的调用成本？
- 如何避免 Agent 之间反复交接？

## 第七章：流式执行、可观测性与生产工程化

**目标：** 掌握 LangGraph 在真实后端服务中的集成方式。

| 知识点 | 复习重点 |
| --- | --- |
| stream / astream | 同步、异步流式执行 |
| Stream Modes | `updates`、`values`、`messages`、`custom` |
| Async | 异步节点与并发执行 |
| Timeout | 超时控制 |
| Retry Policy | 重试策略 |
| Idempotency | 幂等性设计 |
| Caching | 节点缓存 |
| LangSmith | 追踪、调试、评估 |
| LangGraph Server | 服务化运行 |
| LangGraph Studio | 可视化调试 |
| FastAPI Integration | 后端 API 集成 |
| Docker Deployment | 容器化部署 |

**工程重点：**

- SSE 如何透传 LangGraph 的流式输出？
- 如何区分 Token 流与状态更新流？
- 如何记录每个节点的执行耗时？
- 如何处理客户端断开连接？
- 如何设计生产环境的持久化和重试？
- 如何监控 Token 消耗、执行失败率和延迟？

## 第八章：综合工程实战

通过项目把前面知识组合起来，不再孤立地学习零散 API。

| 项目 | 核心技术 | 训练目标 |
| --- | --- | --- |
| RAG Agent | Retriever、State、ToolNode | 检索与生成 |
| ReAct Agent | Tool Calling、Conditional Edge | 工具调用循环 |
| 人工审核系统 | Checkpoint、Interrupt | 人机协作 |
| 多 Agent 研究系统 | Supervisor、Subgraph | 多 Agent 协作 |
| NL2SQL Agent | Router、Tool、HITL | 数据库查询与安全审核 |
| 企业级 AI 工作流 | 全部核心模块 | 生产级架构设计 |

------------------------------------------------------------------------

## 复习时间建议

| 模块 | 建议时间 | 掌握标准 |
| --- | --- | --- |
| 核心架构 | 30 分钟 | 能独立构建 Graph |
| 状态管理 | 40 分钟 | 能设计复杂 State |
| 流程控制 | 45 分钟 | 能处理循环、并行、路由 |
| Agent 工具调用 | 40 分钟 | 能实现完整 Agent Loop |
| 持久化与 HITL | 45 分钟 | 能实现中断恢复 |
| 多 Agent | 40 分钟 | 能进行架构选型 |
| 工程化 | 45 分钟 | 能集成到后端服务 |
| 综合实战 | 按项目安排 | 能独立设计和实现 |

------------------------------------------------------------------------

## 单个知识点的固定复习模板

后续每个知识点严格按照以下结构讲解，不扩展无关知识。

### 示例：Command

**1. 是什么？**

Command 是 LangGraph
提供的控制对象，可以在节点执行时同时返回状态更新和下一步路由指令。

**2. 核心 API 是什么？**

``` python
from langgraph.types import Command

def review_node(state):
    return Command(
        update={"status": "approved"},
        goto="next_node",
    )
```

**3. 工程中怎么用？**

适合节点需要根据业务判断，同时修改状态并决定后续执行路径的场景，例如审批、任务分派和动态路由。

**4. 有什么坑？**

-   `goto` 指定的目标节点必须符合图的执行设计。
-   不要把所有路由逻辑都塞进 Command，简单固定流程仍然使用普通边。
-   注意状态更新与并行节点的合并规则。
-   涉及人工中断恢复时，要结合 Checkpointer 和 Thread 使用。

------------------------------------------------------------------------

## 复习完成标准

完成本大纲后，应能够：

1.  独立设计并构建 LangGraph 工作流。
2.  根据业务需要设计 State 和 Reducer。
3.  合理使用条件路由、Command、Send 和 Subgraph。
4.  实现带工具调用、循环和异常处理的 Agent。
5.  实现 Checkpoint、长期记忆和人在回路。
6.  根据场景选择单 Agent 或多 Agent 架构。
7.  将 LangGraph 集成到 FastAPI 等后端服务。
8.  理解基本执行机制，并能定位常见工程问题。
