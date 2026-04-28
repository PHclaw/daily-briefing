# 每日简报配置

## 默认设置

```json
{
  "city": "Beijing",
  "news_type": "tech",
  "news_count": 5,
  "voice_enabled": false,
  "voice_speed": 1.0,
  "include_weather": true,
  "include_quote": true
}
```

## 新闻源

| 类型 | 源 | 说明 |
|---|---|---|
| tech | tech-news-digest | 100+ 科技媒体聚合 |
| finance | 待集成 | 财经新闻源 |
| general | news-summary | 国际综合新闻 |

## 天气 API

使用 wttr.in 免费 API，无需密钥。

限制：
- 每分钟最多 100 次请求
- 无需注册

## 城市名称

支持中文和英文：
- 北京 / Beijing
- 上海 / Shanghai
- 深圳 / Shenzhen
- 广州 / Guangzhou

## 语音配置

使用 OpenClaw 内置 TTS 服务。

支持的参数：
- `channel`: 输出通道
- `text`: 要朗读的文本
