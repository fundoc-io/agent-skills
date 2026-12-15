# Java 外部服务集成

## 合同归属与导航

对稳定、持续维护或多调用方的外部服务，沿用工程已有 Retrofit、Feign、RestTemplate、WebClient、RPC Stub 或 SDK 等方式。API 路径、方法、参数绑定、请求和响应合同在合理的 Client/Adapter 边界明确归属，业务调用方关注操作及结果。利用 Java 类型、泛型、接口引用、IDE Find Usages 和编译检查定位实际消费者及变更影响，而不是依赖全文搜索 URL、动态 Map 键和手工数组。静态追踪不能替代真实序列化及跨服务合同验证。

示例（仅示意已有声明式 Client，不要求引入新框架）：

```java
public interface CatalogApi {
    @POST("/api/items/query")
    ApiResponse<PageData<Item>> listItems(@Body ItemQuery request);

    @POST("/api/items/update")
    ApiResponse<Void> updateItem(@Body ItemUpdate request);
}
```

从接口进入请求模型、响应模型及调用方；共同响应结构可复用泛型。稳定且实际消费的字段合理类型化；动态结构可使用 JSON Tree、Map 等，不消费响应正文可用适当 Void 合同。不要完整映射所有无关字段或机械建立每接口一个 Client、Adapter、Mapper。按服务或实际子领域组织，不预设类数量。

## 请求构造与局部复用

优先框架的路径参数、Query 参数绑定、URI Template/Builder 等能力，注意编码、可选参数、路径分段及请求正文。稳定操作不应在各业务调用点反复拼接 URL、复杂参数或解释原始响应。路径只在明确 API 定义使用时直接字面量合理，无需全局 URL 常量类。原生 exchange 或少量简单调用在合适边界内完全正常。

复用已有 Base URL、认证、拦截器、超时、序列化及错误处理。当前 Client 独有的通用检查可以是私有方法；实际跨 Client 共享能力才考虑共享定义。不重复实现框架已经提供的行为，不为有限调用建设 HTTP 平台或强行引入新依赖。

## 失败与实际合同

核对真实框架及配置下的非成功 HTTP 响应、业务错误码、超时、解析失败、缺失字段和重试行为。例如 RestTemplate 默认错误处理通常会对 4xx/5xx 抛异常，自定义配置可能不同；不要只凭额外状态判断假设已覆盖错误。区分不存在、空数据及服务不可用；Best Effort 降级仅在调用语义允许时使用，必要时记录原因并保留异常链。重试须符合幂等及业务副作用要求。认证及敏感载荷不进入不必要的日志。

验证真实请求绑定、响应映射及消费者处理，按风险使用实际服务、合同测试或代表性集成环境；Mock 只能证明其设定范围。接口字段调整时沿类型和引用核对相关消费者、序列化别名及动态边界，不为开发期旧测试保留虚构兼容。
