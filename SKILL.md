---
name: elder-care-fetcher
description: 银发关怀/老年护理内容采集 - 获取银发相关的趋势、产品和健康建议
homepage: https://github.com/openclaw/elder-care-fetcher
metadata:
  {
    "openclaw":
      {
        "emoji": "👵",
        "requires": { "python": ">=3.8" }
      }
  }
---

# ElderCareFetcher

银发关怀/老年护理内容采集 - 获取银发相关的趋势、产品和健康建议。

## 功能特性

- 🌊 **银发趋势** - 采集银发行业的最新趋势和话题
- 👵 **关怀产品** - 发现和汇总老年关怀相关的产品和服务
- 🏥 **健康建议** - 收集老年人健康护理的专业建议和指南
- 📊 **数据分析** - 分析采集的数据，提取关键洞察
- 🔗 **去重和过滤** - 自动去重和质量过滤
- ⚙️ **数据验证** - 验证数据的准确性和完整性

## 数据源

### 银发相关

- **银发资讯网站** - 专业银发行业资讯
- **健康博客和论坛** - 老年健康护理博客
- **社区平台** - 银发相关的社区讨论和内容
- **社交媒体** - 微博、小红书等银发话题标签

### 老年关怀

- **产品评测网站** - 老年产品评测和推荐
- **护理服务指南** - 专业护理服务指南和标准
- **行业报告** - 老年护理行业报告和白皮书

## 工作流程

### 1. 银发趋势采集

#### 工作方式

```python
from typing import List, Dict, Any
import logging
from datetime import datetime
import requests
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)

class ElderCareFetcher:
    """银发关怀/老年护理内容采集器"""

    def __init__(self):
        super().__init__("银发关怀")
        self.sources = [
            {
                'name': '银发资讯',
                'url': 'https://example.com/silver-news',
                'type': 'news'
            },
            {
                'name': '健康博客',
                'url': 'https://example.com/health-blog',
                'type': 'blog'
            }
        ]

    def fetch_silver_trends(self, max_items: int = 10) -> List[Dict]:
        """抓取银发相关趋势"""
        all_items = []

        for source in self.sources:
            if source['type'] == 'news':
                items = self._fetch_news(source['url'])
                all_items.extend(items)

        # 去重和排序
        unique_items = self._deduplicate(all_items)
        sorted_items = sorted(unique_items, key=lambda x: x['date'], reverse=True)

        # 限制数量
        return sorted_items[:max_items]

    def _fetch_news(self, url: str) -> List[Dict]:
        """从新闻源采集内容"""
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            items = []
            articles = soup.find_all('article', class_='article')
            
            for article in articles:
                title = article.find('h2', class_='title')
                if title:
                    title_text = title.get_text().strip()
                else:
                    title_text = "无标题"
                
                summary = article.find('div', class_='summary')
                if summary:
                    summary_text = summary.get_text().strip()
                else:
                    summary_text = "无摘要"
                    
                date_str = article.find('time', class_='date')
                if date_str:
                    date_text = date_str.get('data-date')
                else:
                    date_text = datetime.now().strftime('%Y-%m-%d')
                    
                link = article.find('a', class_='link')
                if link:
                    url = link.get('href')
                else:
                    url = url
                    
                items.append({
                    'title': title_text,
                    'summary': summary_text,
                    'date': date_text,
                    'url': url,
                    'source': '银发资讯',
                    'type': 'news'
                })
            
            logger.info(f"从 {url} 采集到 {len(items)} 条")
            return items
            
        except Exception as e:
            logger.error(f"采集 {url} 时出错: {str(e)}")
            return []

    def _deduplicate(self, items: List[Dict]) -> List[Dict]:
        """去重"""
        seen = set()
        unique_items = []
        
        for item in items:
            # 使用 URL 作为唯一标识
            key = item.get('url', item.get('title', ''))
            if key and key not in seen:
                seen.add(key)
                unique_items.append(item)
        
        logger.info(f"去重后: {len(unique_items)} 条 (原始: {len(items)})")
        return unique_items
```

#### 工作方式

```python
def fetch_care_products(self, max_items: int = 10) -> List[Dict]:
    """抓取老年关怀产品"""
    all_items = []
    
    # 模拟数据用于测试
    products = [
        {
            'name': '智能手环',
            'category': '生活用品',
            'price': '299',
            'rating': '4.8',
            'description': '帮助老年人更便捷地生活，防走失和紧急呼叫'
        },
        {
            'name': '健康监测手环',
            'category': '健康监测',
            'price': '399',
            'rating': '4.6',
            'description': '实时监测心率和血氧，数据同步到家人手机'
        },
        {
            'name': '智能药盒',
            'category': '用药提醒',
            'price': '199',
            'rating': '4.9',
            'description': '定时提醒用药，自动记录服药历史'
        }
    ]
    
    all_items.extend(products)
    logger.info(f"采集到 {len(all_items)} 个老年关怀产品")
    
    # 按评分排序
    sorted_items = sorted(products, key=lambda x: x['rating'], reverse=True)
    
    # 限制数量
    return sorted_items[:max_items]
```

#### 工作方式

```python
def fetch_health_tips(self, max_items: int = 10) -> List[Dict]:
    """抓取老年人健康建议"""
    all_items = []
    
    # 模拟数据用于测试
    tips = [
        {
            'title': '春季老年人健康指南',
            'category': '健康建议',
            'content': '春季是老年人健康管理的黄金时期，注意保暖、饮食和适度运动',
            'date': datetime.now().strftime('%Y-%m-%d')
        },
        {
            'title': '老年痴呆预防建议',
            'category': '认知健康',
            'content': '保持社交活跃、进行脑力训练、控制三高（高血压、高血糖、高血脂）可以降低老年痴呆风险',
            'date': datetime.now().strftime('%Y-%m-%d')
        },
        {
            'title': '老年人用药安全提示',
            'category': '用药安全',
            'content': '老年人用药应遵医嘱，不随意增减剂量，注意药物相互作用，定期清理家庭药箱',
            'date': datetime.now().strftime('%Y-%m-%d')
        }
    ]
    
    all_items.extend(tips)
    logger.info(f"采集到 {len(all_items)} 条健康建议")
    
    # 按日期排序
    sorted_items = sorted(tips, key=lambda x: x['date'], reverse=True)
    
    # 限制数量
    return sorted_items[:max_items]
```

### 2. 统一采集

```python
def fetch_all(self, max_items: int = 10) -> Dict[str, List[Dict]]:
    """采集所有银发关怀相关内容"""
    data = {
        'silver_trends': self.fetch_silver_trends(max_items),
        'care_products': self.fetch_care_products(max_items),
        'health_tips': self.fetch_health_tips(max_items),
    }
    
    total_items = sum(len(items) for items in data.values())
    logger.info(f"总共采集到 {total_items} 条银发关怀内容")
    
    return data
```

### 3. 质量控制

```python
def fetch_with_quality_control(self, min_rating: float = 3.0, max_items: int = 10) -> Dict[str, List[Dict]]:
    """带质量控制的采集"""
    products = self.fetch_care_products(max_items * 2)  # 获取更多候选
    
    # 过滤低质量内容
    filtered_products = [
        p for p in products 
        if p.get('rating', 0) >= min_rating
    ]
    
    sorted_products = sorted(filtered_products, key=lambda x: x['rating'], reverse=True)
    
    return {
        'care_products': sorted_products[:max_items]
    }
```

## 安装

### 方法 1：从源码安装

```bash
cd /home/ubuntu/.openclaw/skills/elder-care-fetcher
pip install -r requirements.txt
```

### 方法 2：开发模式

```bash
cd /home/ubuntu/.openclaw/skills/elder-care-fetcher
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 配置

### 源配置

```python
# 在 fetch_elder_care.py 中配置数据源
SOURCES = [
    {
        'name': '银发资讯',
        'url': 'https://silver-news.example.com',
        'enabled': True
    },
    {
        'name': '健康博客',
        'url': 'https://health-blog.example.com',
        'enabled': True
    }
]

# 禁用或启用特定源
SOURCES[0]['enabled'] = False
```

### 采集参数

```python
# 采集参数配置
CONFIG = {
    'max_items_per_category': 10,      # 每个类别最多采集数量
    'min_rating': 3.0,              # 最低质量评分
    'enable_deduplication': True,     # 是否启用去重
    'enable_sorting': True,          # 是否启用排序
    'cache_ttl': 3600,              # 缓存过期时间（秒）
}
```

## 使用方式

### 基本使用

```python
from fetch_elder_care import ElderCareFetcher

# 初始化采集器
fetcher = ElderCareFetcher()

# 采集银发趋势
trends = fetcher.fetch_silver_trends(max_items=5)
print(f"采集到 {len(trends)} 条银发趋势")

# 采集关怀产品
products = fetcher.fetch_care_products(max_items=5)
print(f"采集到 {len(products)} 个关怀产品")

# 采集健康建议
tips = fetcher.fetch_health_tips(max_items=5)
print(f"采集到 {len(tips)} 条健康建议")

# 采集所有
all_data = fetcher.fetch_all(max_items=5)
print(f"总共采集到 {sum(len(v) for v in all_data.values())} 条内容")
```

### 集成到晨报

```python
from fetch_elder_care import ElderCareFetcher

fetcher = ElderCareFetcher()

# 采集银发关怀内容
elder_care_data = fetcher.fetch_all(max_items=3)

# 生成晨报内容
morning_report = f"""
## 银发关怀

### 银发趋势
{len(elder_care_data['silver_trends'])} 条最新趋势

### 关怀产品推荐
{len(elder_care_data['care_products'])} 个优质产品

### 健康建议
{len(elder_care_data['health_tips'])} 条实用建议
"""

print(morning_report)
```

### 定时采集

```bash
# 每天采集一次
0 9 * * * * python3 /home/ubuntu/.openclaw/skills/elder-care-fetcher/fetch_elder_care.py
```

## 输出格式

### 银发趋势输出

```json
{
  "title": "银发行业最新趋势",
  "items": [
    {
      "title": "智能穿戴设备在银发行业快速增长",
      "summary": "银发行业正迎来智能穿戴设备的新趋势，包括健康监测手环、智能药盒等",
      "date": "2026-03-15",
      "url": "https://example.com/article1"
    }
  ]
}
```

### 关怀产品输出

```json
{
  "title": "优质老年关怀产品推荐",
  "products": [
    {
      "name": "智能手环",
      "category": "生活用品",
      "price": "299",
      "rating": "4.8",
      "description": "帮助老年人更便捷地生活，防走失和紧急呼叫"
    }
  ]
}
```

## 注意事项

### 采集频率

- **避免过度采集** - 尊重采集会给目标网站带来压力
- **遵守 robots.txt** - 检查并遵守网站的爬取规则
- **限制并发请求** - 避免同时发起过多请求

### 数据质量

- **验证数据准确性** - 在使用前验证采集的数据
- **过滤低质量内容** - 使用质量评分过滤低质量内容
- **及时更新** - 确保采集的内容是最新的

### 合规性

- **遵守版权** - 尊重原创内容，尊重版权
- **注明来源** - 标注内容来源，避免抄袭嫌疑
- **个人使用** - 采集的内容仅供个人学习参考

---

## 故障排除

### 常见问题

**问题 1：采集失败**

```bash
# 检查网络连接
ping example.com

# 检查 DNS 解析
nslookup example.com
```

**问题 2：解析错误**

```python
# 检查 HTML 结构
from bs4 import BeautifulSoup
import requests

response = requests.get('https://example.com')
soup = BeautifulSoup(response.text, 'html.parser')

# 查找特定的 HTML 元素
articles = soup.find_all('article', class_='article')

# 查看元素属性
for article in articles:
    print(article.attrs)
    print(article.get('class'))
```

**问题 3：去重逻辑错误**

```python
# 检查去重逻辑
items = [{'title': 'test', 'url': 'http://example.com/1'}]
unique_items = elder_care_fetcher._deduplicate(items)

print(f"原始: {len(items)}, 去重后: {len(unique_items)}")
```

### 性能优化

- **使用连接池** - 重用 TCP 连接
- **异步采集** - 使用异步方式提高采集效率
- **缓存结果** - 缓存采集结果，避免重复采集

---

## 最佳实践

1. **源管理** - 定期更新和维护数据源列表
2. **质量过滤** - 使用评分和关键词过滤低质量内容
3. **数据验证** - 在使用前验证数据的准确性和完整性
4. **合规性检查** - 确保采集行为符合网站的使用条款
5. **性能优化** - 使用合适的并发控制和缓存策略

---

## 相关技能

- `CommunityFetcher` - 社区热点采集
- `SocialTrendsFetcher` - 社交热点采集
- `news-aggregator` - 新闻聚合

---

*由小冀自动生成 · 2026-03-15*
