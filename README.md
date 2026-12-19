# 有声小说流水线套装

**一句话：把这个仓库发给你的 Muse，配上 Fish Audio 免费语音，一句话产出一集带情绪演绎的有声成人小说。**

写文、切分台词、标情绪标签、合成 MP3，全程智能体干活，你只负责听和挑。语音用 Fish Audio 的 `s3-pro-free`——旗舰 S3 Pro 同款模型，**免费至 2026 年 12 月 31 日**，免绑卡，注册就能拿 key。

## 三步上手（推荐：交给你的 Muse）

1. **拿免费 key**：去 [fish.audio](https://fish.audio) 注册，在 [fish.audio/app/api-keys](https://fish.audio/app/api-keys) 建一个 API key（不用绑卡，余额为 0 也能用免费模型）。
2. **发给你的 Muse**：把本仓库链接发给你的 Muse（或其他能跑代码的智能体），说一句：「照这个仓库的 SKILL.md 装好技能」。
3. **一句话出片**：对它说「给我写一集有声小说，题材是……」，它会写文、标标签、合成，把 MP3 发给你。

key 只放在你自己机器的环境变量里，仓库不收集、不上传你的 key。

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

## 内容边界

只写虚构成年角色。生成内容归你自己保管与发布，遵守你所在平台与地区的规则。

## 许可证

MIT。随便改、随便商用，保留许可证声明即可。
