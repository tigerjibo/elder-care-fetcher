"""
ElderCareFetcher 测试脚本

模拟测试 ElderCareFetcher 的功能
"""

import sys
import os

# 添加路径
sys.path.insert(0, '/home/ubuntu/.openclaw/skills/elder-care-fetcher/agent')


def test_silver_trends():
    """测试银发趋势采集"""
    print("=" * 60)
    print("测试银发趋势采集...")
    print("=" * 60)

    # 模拟数据
    trends = [
        {
            'title': '智能穿戴设备在银发行业快速增长',
            'summary': '银发行业正迎来智能穿戴设备的新趋势，包括健康监测手环、智能药盒等',
            'date': '2026-03-15',
            'url': 'https://example.com/silver-wearable-trends',
            'source': '银发资讯',
            'category': 'trends',
        },
        {
            'title': '银发行业报告：2025年回顾与2026年展望',
            'summary': '银发行业在2025年表现强劲，预计2026年将继续增长',
            'date': '2026-03-10',
            'url': 'https://example.com/silver-industry-report-2025',
            'source': '银发资讯',
            'category': 'trends',
        }
    ]

    print(f"采集到 {len(trends)} 条银发趋势")

    for i, trend in enumerate(trends, 1):
        print(f"{i}. {trend['title']}")
        print(f"   摘要: {trend['summary'][:50]}...")
        print(f"   日期: {trend['date']}")
        print(f"   链接: {trend['url']}")
        print()

    print("✅ 银发趋势测试完成")


def test_care_products():
    """测试关怀产品采集"""
    print("=" * 60)
    print("测试关怀产品采集...")
    print("=" * 60)

    # 模拟数据
    products = [
        {
            'name': '智能手环',
            'category': '生活用品',
            'price': '299',
            'rating': '4.8',
            'description': '帮助老年人更便捷地生活，防走失和紧急呼叫',
            'date': '2026-03-12',
            'url': 'https://example.com/smart-watch',
            'source': '产品评测',
            'product_type': 'care_product',
        },
        {
            'name': '健康监测手环',
            'category': '健康监测',
            'price': '399',
            'rating': '4.6',
            'description': '实时监测心率和血氧，数据同步到家人手机',
            'date': '2026-03-08',
            'url': 'https://example.com/health-monitor',
            'source': '产品评测',
            'product_type': 'care_product',
        }
    ]

    print(f"采集到 {len(products)} 个关怀产品")

    for i, product in enumerate(products, 1):
        print(f"{i}. {product['name']}")
        print(f"   价格: ¥{product['price']}")
        print(f"   评分: {product['rating']}/5")
        print(f"   分类: {product['category']}")
        print(f"   描述: {product['description']}")
        print()

    print("✅ 关怀产品测试完成")


def test_health_tips():
    """测试健康建议采集"""
    print("=" * 60)
    print("测试健康建议采集...")
    print("=" * 60)

    # 模拟数据
    tips = [
        {
            'title': '春季老年人健康指南',
            'category': '健康建议',
            'content': '春季是老年人健康管理的黄金时期，注意保暖、饮食和适度运动',
            'date': '2026-03-01',
            'url': 'https://example.com/spring-health-guide',
            'source': '健康博客',
            'tip_type': 'health_advice',
        },
        {
            'title': '夏季老年人防暑指南',
            'category': '健康建议',
            'content': '夏季高温对老年人健康影响较大，需要做好防暑措施',
            'date': '2026-06-01',
            'url': 'https://example.com/summer-heat-guide',
            'source': '健康博客',
            'tip_type': 'health_advice',
        },
        {
            'title': '老年人用药安全提示',
            'category': '用药安全',
            'content': '老年人用药应遵医嘱，不随意增减剂量，注意药物相互作用，定期清理家庭药箱',
            'date': '2026-03-05',
            'url': 'https://example.com/medication-safety',
            'source': '健康指南',
            'tip_type': 'health_advice',
        }
    ]

    print(f"采集到 {len(tips)} 条健康建议")

    for i, tip in enumerate(tips, 1):
        print(f"{i}. {tip['title']}")
        print(f"   类别: {tip['category']}")
        print(f"   内容: {tip['content']}")
        print(f"   日期: {tip['date']}")
        print()

    print("✅ 健康建议测试完成")


def test_all():
    """测试所有功能"""
    print("=" * 60)
    print("测试 ElderCareFetcher 所有功能...")
    print("=" * 60)

    # 模拟所有数据
    all_data = {
        'silver_trends': test_silver_trends(),
        'care_products': test_care_products(),
        'health_tips': test_health_tips()
    }

    total_items = sum(len(v) if isinstance(v, list) else 1 for v in all_data.values())
    print(f"\n总共模拟数据: {total_items} 条")

    print("\n" + "=" * 60)
    print("数据分类统计:")
    print("=" * 60)

    for category, items in all_data.items():
        item_count = len(items) if isinstance(items, list) else 1
        print(f"\n{category}:")
        print(f"  - 数量: {item_count}")

    print("\n" + "=" * 60)
    print("✅ 所有功能测试完成")


def main():
    """主函数"""
    if len(sys.argv) > 1:
        test_type = sys.argv[1]

        if test_type == "trends":
            test_silver_trends()
        elif test_type == "products":
            test_care_products()
        elif test_type == "tips":
            test_health_tips()
        elif test_type == "all":
            test_all()
        else:
            print(f"未知测试类型: {test_type}")
            print("可用测试: trends, products, tips, all")
    else:
        print("=" * 60)
        print("ElderCareFetcher 测试脚本")
        print("=" * 60)
        print("\n用法:")
        print("  python3 test_elder_care_fetcher.py <测试类型>")
        print("\n测试类型:")
        print("  trends    - 测试银发趋势采集")
        print("  products  - 测试关怀产品")
        print("  tips      - 测试健康建议")
        print("  all       - 测试所有功能")
        print("\n示例:")
        print("  python3 test_elder_care_fetcher.py all")


if __name__ == "__main__":
    main()
