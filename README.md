# 灵感工坊 · 漫画生成器

一个优雅的漫画灵感卡片生成器。选择预设的漫画风格，描述场景后，应用会调用图片生成 API（或在无网络时使用内置模拟器）来一次性生成多张精美的漫画卡片。UI 基于 Streamlit，适合快速灵感迭代与展示。

## 功能亮点

- 🎨 **风格选择面板**：提供霓虹新都、墨影侦探、柔彩幻梦与复古热血四种预设风格。
- 🧠 **智能提示词拼装**：根据描述自动拼接风格化提示词，最大化生成效果的一致性。
- 🪄 **多张卡片同时生成**：一次生成 2-6 张漫画卡片，便于挑选最佳方案。
- 🧪 **无网络模式**：未配置 API 密钥时自动切换到内置模拟器，生成风格化占位图，方便界面预览。

## 快速开始

```bash
python -m venv .venv
source .venv/bin/activate  # Windows 使用 .venv\Scripts\activate
pip install -r requirements.txt
```

### 运行应用

```bash
streamlit run comic_generator/app.py
```

第一次启动会弹出浏览器窗口，界面包含风格选择、描述输入框和生成按钮。填写描述后点击「生成漫画卡片」即可得到一组漫画风格的卡片展示。

## 配置图片生成 API

应用默认使用 [OpenAI Images API](https://platform.openai.com/docs/guides/images) 的兼容接口。通过环境变量进行配置：

```bash
export IMAGE_API_KEY="sk-xxxx"
export IMAGE_API_BASE_URL="https://api.openai.com/v1/images"  # 可选
export IMAGE_API_MODEL="gpt-image-1"  # 可选
export IMAGE_API_TIMEOUT=60  # 可选
```

若未设置 `IMAGE_API_KEY`，应用会使用 `MockImageAPIClient` 返回带有风格信息的占位图，方便在离线或演示环境下展示 UI。

## 项目结构

```
comic_generator/
  app.py          # Streamlit 前端入口
  api.py          # 真正的 API 调用与模拟客户端
  styles.py       # 漫画风格数据与提示词模板
requirements.txt  # 依赖列表
```

## 运行测试

```bash
pytest
```

## 许可证

MIT
