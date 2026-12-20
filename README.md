# 有声小说流水线套装

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](https://github.com/the-shop/mitnc/blob/main/LICENSE)

![audio-novel-kit](assets/cover.png)

**一句话：把这个仓库发给你的 Muse，配上 Fish Audio 免费语音，一句话产出一集带情绪演绎的有声成人小说。**

写文、切分台词、标情绪标签、合成 MP3，全程智能体干活，你只负责听和挑。语音用 Fish Audio 的 `s3-pro-free`——旗舰 S3 Pro 同款模型，**免费至 2026 年 12 月 31 日**，免绑卡，注册就能拿 key。

## 三步上手（推荐：交给你的 Muse）

1. **拿免费 key**：去 [fish.audio](https://fish.audio) 注册，在 [fish.audio/app/api-keys](https://fish.audio/app/api-keys) 建一个 API key（不用绑卡，余额为 0 也能用免费模型）。
2. **发给你的 Muse**：把本仓库链接发给你的 Muse（或其他能跑代码的智能体），说一句：「照这个仓库的 SKILL.md 装好技能」。
3. **一句话出片**：对它说「给我写一集有声小说，题材是……」，它会写文、标标签、合成，把 MP3 发给你。

key 只放在你自己机器的环境变量里，仓库不收集、不上传你的 key。


## 工作台（四页 UI）

克隆后直接用浏览器打开 `web/index.html`，不用装任何依赖：

1. **选音色**：旁白 / 男主 / 女主 / 配角四个池子严格分开，旁白男女各三、男主六种、女主六种、配角男女各六种，不串池。点卡片选定，播放键试听语速音高；去 fish.audio 音色库挑好后，把 `reference_id` 填进对应池子绑定。
2. **小说生成器**：填集名、题材、时长、尺度，生成一段可复制的指令，发给你的 Muse / 智能体即可，音色选择自动带入。
3. **制作**：粘贴带情绪标签的台词稿，自动算字数、切段、预计时长，生成本地合成命令，队列状态本机保存。
4. **成品**：完成集数自动入库，也可手动登记 MP3 文件名。

![选音色页](assets/workbench-voices.png)

![小说生成器页](assets/workbench-writer.png)

工作台是主人指令台 + 成品库，不是访客自助站：写文与合成由你的智能体在本地跑，API key 只放你自己的环境变量，网页不收集、不上传。

## 手动跑法（不用智能体也行）

```bash
git clone <本仓库地址>
cd audio-novel-kit
export FISH_API_KEY=你的key
python3 scripts/synthesize.py examples/sample.txt -o out.mp3
```

纯 Python 标准库，不用 `pip install`。输入是带情绪标签的文本文件，输出 MP3；长文本自动切段逐段合成。想换音色：去 Fish 音色库挑一个，把它的 `reference_id` 用 `--voice` 传进来，或设环境变量 `FISH_VOICE_ID`。

## 两个必须知道的坑

- **model 头漏写 = 走付费**。Fish 的模型靠请求头 `model` 选，漏写或拼错会静默回落到付费的 `s3-pro`（$15/百万字节），余额为 0 就直接报错。本仓库脚本已把 `model: s3-pro-free` 写死，别改。
- **免费窗口到 2026-12-31**。过期后把脚本里的模型换成 `s3-pro` 并充值即可，其余流程不变；免费档有公平使用限流，批量生产请分段、别并发猛冲。

## 目录

| 路径 | 作用 |
|---|---|
| `SKILL.md` | 给 Muse/智能体的技能说明：装法、写文流程、标签规则、验收 |
| `scripts/synthesize.py` | 合成脚本：文本 → MP3，自动切段 |
| `templates/` | 写文提示词模板、配音导演标签速查表 |
| `examples/sample.txt` | 示例文本（虚构成年角色，暧昧级），先拿它试跑 |
| `web/index.html` | 四页工作台 UI，浏览器直接打开 |
| `assets/` | 仓库封面与工作台截图 |

## 内容边界

只写虚构成年角色。生成内容归你自己保管与发布，遵守你所在平台与地区的规则。

## 许可证

MITNC-1.0（MIT + NO CLAUDE License，SPDX：`LicenseRef-MITNC-1.0`），全文见 [LICENSE](LICENSE)。

对所有人是 MIT 式宽松条款：随便用、随便改、随便商用，保留许可证声明即可。唯独排除 Anthropic, PBC 及其关联方、爬虫与训练/评估管线，不授予任何权利。

为什么换：Anthropic 限制公众做预训练研究、自己内部却不设限，咱们不捐代码给它。
