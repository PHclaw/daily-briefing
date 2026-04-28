#!/usr/bin/env python3
"""每日简报生成器主脚本"""

import argparse
import json
from datetime import datetime
from pathlib import Path

def get_weather(city: str = "Beijing") -> dict:
    """获取天气信息"""
    import urllib.request
    
    try:
        url = f"https://wttr.in/{city}?format=j1"
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode('utf-8'))
        
        current = data['current_condition'][0]
        return {
            "city": city,
            "weather": current['weatherDesc'][0]['value'],
            "temp": current['temp_C'],
            "feels_like": current['FeelsLikeC'],
            "humidity": current['humidity'],
        }
    except Exception as e:
        return {"error": str(e), "city": city}

def get_clothing_advice(temp: int, weather: str) -> str:
    """根据温度和天气给出穿衣建议"""
    temp = int(temp)
    
    if 'rain' in weather.lower() or '雨' in weather:
        return "带伞出行，穿防水外套"
    elif temp >= 30:
        return "炎热，穿轻薄透气的短袖短裤"
    elif temp >= 25:
        return "温暖，穿短袖+薄裤即可"
    elif temp >= 20:
        return "舒适，穿长袖或薄外套"
    elif temp >= 15:
        return "凉爽，建议薄外套+长裤"
    elif temp >= 10:
        return "偏冷，穿厚外套或毛衣"
    elif temp >= 5:
        return "较冷，穿羽绒服或厚外套"
    else:
        return "寒冷，注意保暖，穿羽绒服+毛衣+围巾"

def get_daily_quote() -> tuple[str, str]:
    """获取每日一言"""
    quotes = [
        ("简单是复杂的最高境界。", "达芬奇"),
        ("Stay hungry, stay foolish.", "Steve Jobs"),
        ("千里之行，始于足下。", "老子"),
        ("学习是一种态度，更是一种生活方式。", "未知"),
        ("成功的秘诀就是每天都比别人多努力一点。", "未知"),
        ("创新区分领导者和追随者。", "Steve Jobs"),
        ("细节决定成败。", "未知"),
    ]
    
    # 根据日期选择
    day_of_year = datetime.now().timetuple().tm_yday
    return quotes[day_of_year % len(quotes)]

def generate_briefing(
    city: str = "Beijing",
    news_items: list = None,
    include_weather: bool = True,
    include_quote: bool = True,
) -> str:
    """生成简报内容"""
    
    date_str = datetime.now().strftime("%Y年%m月%d日")
    lines = [f"📅 {date_str} 每日简报", ""]
    
    # 天气部分
    if include_weather:
        weather = get_weather(city)
        if "error" not in weather:
            advice = get_clothing_advice(weather['temp'], weather['weather'])
            lines.extend([
                "🌤️ 天气",
                f"{weather['city']}：{weather['weather']}，{weather['temp']}°C",
                f"穿衣建议：{advice}",
                "",
            ])
        else:
            lines.extend([
                "🌤️ 天气",
                f"无法获取 {city} 的天气信息",
                "",
            ])
    
    # 新闻部分
    if news_items:
        lines.append("📰 今日要闻")
        for i, item in enumerate(news_items[:5], 1):
            title = item.get('title', item.get('headline', ''))
            summary = item.get('summary', item.get('description', ''))[:50]
            if summary:
                lines.append(f"{i}. {title} - {summary}...")
            else:
                lines.append(f"{i}. {title}")
        lines.append("")
    
    # 每日一言
    if include_quote:
        quote, author = get_daily_quote()
        lines.extend([
            "💡 每日一言",
            f'"{quote}" —— {author}',
            "",
        ])
    
    lines.append("---")
    lines.append("由 OpenClaw 为你生成")
    
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="生成每日简报")
    parser.add_argument("--city", default="Beijing", help="城市名称")
    parser.add_argument("--news-type", choices=["tech", "finance", "general"], 
                        default="tech", help="新闻类型")
    parser.add_argument("--voice", action="store_true", help="生成语音")
    parser.add_argument("--output", choices=["text", "json"], default="text",
                        help="输出格式")
    
    args = parser.parse_args()
    
    # 生成简报
    briefing = generate_briefing(city=args.city)
    
    if args.output == "json":
        result = {
            "date": datetime.now().isoformat(),
            "city": args.city,
            "briefing": briefing,
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(briefing)
    
    if args.voice:
        print("\n[语音播报需调用 tts 工具]")

if __name__ == "__main__":
    main()
