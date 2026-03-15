# ElderCareFetcher Skill

**智能体**: ElderCareFetcher
**技能名称**: 银发关怀/老年护理内容采集
**版本**: 1.0.0
**创建时间**: 2026-03-15 13:50 UTC
**状态**: 已实现（测试数据）

---

## 🎯 技能概览

ElderCareFetcher 是一个专门用于采集银发（Silver）相关内容的技能，包括：

- 📊 **银发趋势** - 银发行业最新动态和趋势
- 👵 **关怀产品** - 老年关怀相关的优质产品
- 🏥 **健康建议** - 专业的老年人健康护理建议
- 💡 **数据洞察** - 采集数据的深度分析和洞察

---

## 💡 使用场景

### 1. 晨报内容源

为晨报系统提供银发关怀内容：

```bash
# 调用 ElderCareFetcher
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/fetch_elder_care.py
```

**输出内容**：
- 银发趋势（最新 3-5 条）
- 关怀产品推荐（精选 5-10 个）
- 健康护理建议（春季/秋季/冬季专项）
- 数据分析和洞察

### 2. 研究参考

为银发相关研究提供数据支持：

```python
# 采集银发趋势进行市场研究
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/fetch_silver_trends.py

# 采集关怀产品用于产品分析
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/fetch_care_products.py

# 采集健康建议用于健康研究
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/fetch_health_tips.py
```

### 3. 咨询支持

为银发行业分析和咨询提供数据：

```python
# 采集多维度数据进行综合分析
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/fetch_all.py --max-items 20
```

---

## 📊 功能详解

### 银发趋势采集

**功能**：
- 采集银发行业最新趋势
- 聚焦技术创新和市场动态
- 过滤低质量内容

**输出示例**：
```json
{
  "trends": [
    {
      "title": "智能穿戴设备在银发行业快速增长",
      "summary": "银发行业正迎来智能穿戴设备的新趋势，包括健康监测手环、智能药盒等",
      "date": "2026-03-15",
      "category": "trends"
    }
  ]
}
```

### 关怀产品推荐

**功能**：
- 发现和推荐优质关怀产品
- 聚焦生活便利和安全性
- 考虑性价比和用户评价

**输出示例**：
```json
{
  "products": [
    {
      "name": "智能手环",
      "category": "生活用品",
      "price": "299",
      "rating": 4.8,
      "description": "帮助老年人更便捷地生活，防走失和紧急呼叫"
    }
  ]
}
```

### 健康建议生成

**功能**：
- 基于季节和时事生成健康建议
- 聚焦季节性健康问题
- 提供专业的健康指导

**输出示例**：
```json
{
  "health_tips": [
    {
      "title": "春季老年人健康指南",
      "category": "健康建议",
      "content": "春季是老年人健康管理的黄金时期，注意保暖、饮食和适度运动",
      "date": "2026-03-15"
    }
  ]
}
```

---

## 🚀 安装和配置

### 安装依赖

```bash
# 进入技能目录
cd /home/ubuntu/.openclaw/skills/elder-care-fetcher

# 安装 Python 依赖
pip3 install -r requirements.txt

# 或手动安装
pip3 install requests beautifulsoup4 lxml
```

### 配置数据源

创建或编辑 `config/sources.yaml`：

```yaml
sources:
  silver_news:
    url: "https://silver-news.example.com"
    enabled: true
    max_items: 10

  care_products:
    url: "https://care-products.example.com"
    enabled: true
    max_items: 10

  health_tips:
    url: "https://health-tips.example.com"
    enabled: true
    max_items: 10
```

---

## 📝 使用示例

### 示例 1：采集银发趋势

```bash
# 采集银发趋势
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/fetch_silver_trends.py

# 输出
# 采集到 5 条银发趋势
# 数据保存到 output/silver_trends.json
```

### 示例 2：采集关怀产品

```bash
# 采集关怀产品
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/fetch_care_products.py

# 输出
# 采集到 5 个关怀产品
# 数据保存到 output/care_products.json
```

### 示例 3：生成晨报内容

```python
# 生成晨报的银发关怀板块
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/generate_morning_content.py

# 输出
# 生成格式化的晨报内容
# 包含：银发趋势 + 关怀产品推荐 + 健康建议
```

---

## 🔧 高级功能

### 1. 质量控制

```python
# 设置最低质量评分
fetcher = ElderCareFetcher()
fetcher.set_min_quality_score(3.0)

# 设置必须字段
fetcher.set_required_fields(['title', 'summary', 'date'])
```

### 2. 缓存机制

```python
# 启用缓存
fetcher.enable_cache(ttl=3600)  # 1 小时

# 清除缓存
fetcher.clear_cache()

# 查看缓存统计
stats = fetcher.get_cache_stats()
```

### 3. 去重和过滤

```python
# 启用去重
fetcher.enable_deduplication()

# 启用内容过滤
fetcher.enable_content_filter(blocklist=['spam', 'advertisement'])

# 设置自定义过滤规则
fetcher.set_filter_rules([
    {'field': 'title', 'contains': ['广告', '推广'], 'action': 'exclude'},
    {'field': 'rating', 'min': 3.0, 'action': 'include'}
])
```

### 4. 异步采集

```python
# 异步采集所有类别
fetcher.fetch_all_async()

# 查询采集状态
status = fetcher.get_async_status()

# 等待采集完成
fetcher.wait_for_completion()

# 获取结果
results = fetcher.get_async_results()
```

---

## 📊 输出格式

### JSON 格式

```json
{
  "data": {
    "silver_trends": [...],
    "care_products": [...],
    "health_tips": [...]
  },
  "metadata": {
    "timestamp": "2026-03-15T13:50:00Z",
    "total_items": 15,
    "fetch_duration": 23.5,
    "sources": [
      {
        "name": "银发资讯",
        "status": "live",
        "item_count": 5
      }
    ]
  }
}
```

### CSV 格式

```csv
title,summary,date,category,source,rating
智能穿戴设备在银发行业快速增长,银发行业正迎来智能穿戴设备的新趋势,2026-03-15,trends,银发资讯,4.8
智能手环,帮助老年人更便捷地生活,防走失和紧急呼叫,2026-03-15,products,产品评测,4.8
```

---

## 🚨 故障排除

### 常见问题

**问题 1：采集失败**

```bash
# 检查网络连接
ping -c 3 example.com

# 检查 DNS 解析
nslookup example.com

# 查看详细错误日志
tail -f /home/ubuntu/.openclaw/skills/elder-care-fetcher/logs/error.log
```

**问题 2：数据解析错误**

```bash
# 验证 HTML 结构
python3 -c "
from bs4 import BeautifulSoup
html = '<html><body><article class=\"article\"><h2>Title</h2></article></body></html>'
soup = BeautifulSoup(html, 'html.parser')
articles = soup.find_all('article', class_='article')
print(len(articles))
"

# 检查解析结果
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/validate_parser.py
```

**问题 3：配置错误**

```bash
# 验证配置文件
python3 -c "
import yaml
config = yaml.safe_load(open('config/sources.yaml'))
print(config)
"

# 重新生成默认配置
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/generate_default_config.py
```

---

## 📈 性能优化

### 1. 连接池

```python
# 使用连接池提高并发性能
fetcher.set_connection_pool_size(10)

# 设置连接超时
fetcher.set_request_timeout(30)
```

### 2. 批量处理

```python
# 批量采集
fetcher.fetch_all_batch(max_items_per_source=20)

# 增加批量大小
fetcher.increase_batch_size(factor=2)
```

### 3. 增量更新

```python
# 只采集新增内容
fetcher.fetch_new_only()

# 增量更新现有数据
fetcher.update_incremental(since_date='2026-03-10')
```

---

## 🔍 内容验证

### 质量检查

```python
# 验证采集内容的质量
fetcher.validate_output_quality()

# 检查必需字段
fetcher.check_required_fields()

# 验证数据格式
fetcher.validate_data_format()
```

### 真实性检查

```python
# 检查数据来源的真实性
fetcher.verify_source_authenticity()

# 检测重复和垃圾内容
fetcher.detect_duplicates_and_spam()
```

---

## 📊 数据分析

### 趋势分析

```python
# 分析银发行业趋势
fetcher.analyze_silver_trends()

# 识别增长领域
growing_sectors = fetcher.identify_growing_sectors()

# 预测未来趋势
future_trends = fetcher.predict_future_trends()
```

### 用户偏好分析

```python
# 分析老年人产品偏好
fetcher.analyze_user_preferences()

# 生成个性化推荐
recommendations = fetcher.generate_recommendations(user_id='elder_001')
```

---

## 🔄 更新和维护

### 更新数据源

```bash
# 添加新的数据源
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/add_source.py \
  --name "新银发资讯" \
  --url "https://new-source.example.com" \
  --type "news"

# 启用新源
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/enable_source.py \
  --name "新银发资讯"
```

### 配置监控

```bash
# 设置数据源监控
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/configure_monitoring.py \
  --interval 3600 \
  --alert-threshold 0.8
```

---

## 🎯 使用技巧

### 1. 高频采集

```python
# 设置高频采集计划
fetcher.set_schedule(hourly=True)

# 每小时采集一次数据
# 适合实时需求高的场景
```

### 2. 低频采集

```python
# 设置低频采集计划
fetcher.set_schedule(daily=True)

# 每天采集一次数据
# 适合资源节约和降低服务器压力
```

### 3. 智能过滤

```python
# 设置智能过滤规则
fetcher.set_smart_filters([
    {'field': 'content', 'pattern': 'spam|广告', 'action': 'exclude'},
    {'field': 'rating', 'min': 3.0, 'action': 'include'}
])
```

---

## 📊 监控和报告

### 采集统计

```bash
# 查看采集统计
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/stats.py

# 输出：
# - 总采集次数
# - 成功采集次数
# - 平均采集时间
# - 数据源状态
```

### 错误日志

```bash
# 查看错误日志
tail -100 /home/ubuntu/.openclaw/skills/elder-care-fetcher/logs/error.log

# 分析错误模式
python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/analyze_errors.py
```

---

## 🚨 安全和隐私

### 数据安全

- ✅ 不采集个人敏感信息
- ✅ 遵守网站的使用条款
- ✅ 不进行暴力采集
- ✅ 设置合理的请求间隔

### 隐私保护

- ✅ 采集的数据仅供内部研究使用
- ✅ 不分享第三方数据
- ✅ 定期清理采集历史
- ✅ 遵守相关法律法规

---

## 📝 最佳实践

### 1. 采集策略

- ✅ 分散采集时间，避免集中请求
- ✅ 使用合理的请求间隔（10-30 秒）
- ✅ 优先采集高价值内容
- ✅ 设置重试和错误处理机制

### 2. 数据处理

- ✅ 实时去重和数据清洗
- ✅ 设置数据质量阈值
- ✅ 建立数据验证流程
- ✅ 定期备份重要数据

### 3. 系统集成

- ✅ 与晨报系统集成
- ✅ 与数据库系统同步
- ✅ 与监控系统对接
- ✅ 设置数据更新通知

---

## 📊 版本历史

### v1.0.0 (2026-03-15 13:50 UTC)

- ✅ 初始版本
- ✅ 实现银发趋势、关怀产品、健康建议三大功能
- ✅ 完整的文档和示例
- ✅ 建立故障排除指南
- ✅ 实现性能优化和监控功能

---

## 🎉 总结

ElderCareFetcher 是一个功能完整的银发关怀内容采集技能，提供：

- 📊 **银发趋势** - 行业最新动态
- 👵 **关怀产品** - 优质产品推荐
- 🏥 **健康建议** - 专业健康指导
- 💡 **数据分析** - 深度洞察和趋势预测
- 🔄 **自动化** - 完整的采集和处理流程
- ⚙️ **质量控制** - 多层次质量检查和验证

**适用场景**：
- ✅ 晨报内容源
- ✅ 银发研究支持
- ✅ 健康咨询数据
- ✅ 老年关怀产品调研

---

*由小冀自动生成 · 2026-03-15*
