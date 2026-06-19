# Qianchuan Master Optimizer

一个面向 Codex / Agent Skills 的巨量千川投放优化 Skill，覆盖：

- 短视频逐秒拆解与素材测试优先级评分
- 计划、素材、商品和直播间漏斗诊断
- 支付 ROI、净 ROI、退款、结算和利润口径
- 直播间画面、主播话术、商品承接分析
- 千川网页语义导航与操作路径记忆
- 带确认、验证、止损和复盘的浏览器/API 执行规范
- 基于真实投放结果的持续学习和规则淘汰

> 非巨量引擎、抖音电商或字节跳动官方项目。

## Why

很多投放方法只看 CTR、支付 ROI 或固定阈值，容易忽略：

- 高点击可能来自错误人群或猎奇
- 支付 ROI 可能被退款和结算质量侵蚀
- 直播间流量问题与直播承接问题需要分开判断
- 素材“看起来好”不代表能稳定放量
- 平台页面会改版，硬编码坐标很脆弱

本 Skill 将创意、投放、直播承接、商品经济模型和退款质量放在同一诊断链路中。

## 30 秒安装

### Windows

```powershell
git clone https://github.com/15002010115-creator/qianchuan-master-optimizer.git
cd qianchuan-master-optimizer
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

也可以双击 `install.cmd`。

没有 Git：下载
[仓库 ZIP](https://github.com/15002010115-creator/qianchuan-master-optimizer/archive/refs/heads/main.zip)，
解压后双击 `install.cmd`。

### macOS / Linux

```bash
git clone https://github.com/15002010115-creator/qianchuan-master-optimizer.git
cd qianchuan-master-optimizer
bash install.sh
```

安装器会复制 Skill 到：

```text
~/.codex/skills/qianchuan-master-optimizer
```

重启 Codex 后即可触发。也可以直接让 Codex 安装 GitHub 目录：

```text
$skill-installer install https://github.com/15002010115-creator/qianchuan-master-optimizer/tree/main/qianchuan-master-optimizer
```

## 立即体验

环境检查：

```bash
python qianchuan_cli.py doctor
```

运行内置诊断案例：

```bash
python qianchuan_cli.py demo
```

创建一个标准投放项目：

```bash
python qianchuan_cli.py init my-qianchuan-project
```

诊断指标 JSON：

```bash
python qianchuan_cli.py diagnose examples/sample_account_metrics.json
```

提取短视频证据：

```bash
python qianchuan_cli.py analyze-video your-video.mp4 --output evidence
```

在 Codex 中使用：

```text
使用 $qianchuan-master-optimizer 分析这批素材，判断哪些值得测试，并给出止损线。
```

## 输入模板

执行 `init` 后会生成：

- `inputs/account_metrics.json`
- `inputs/material_metrics.csv`
- `inputs/live_session.csv`
- `inputs/product_economics.json`
- `materials/`
- `reports/`
- `memory/`

模板采用 UTF-8，并包含字段说明和示例值。

## 三个内置案例

- `examples/case-01-creative.md`：高点击低转化素材
- `examples/case-02-live-room.md`：进房正常但直播承接弱
- `examples/case-03-profit.md`：支付 ROI 好但净 ROI 差

案例使用合成数据，不包含真实商家或账户信息。

## 项目结构

```text
qianchuan-master-optimizer/
  SKILL.md
  agents/openai.yaml
  references/
  scripts/
  assets/
  tests/
```

主要脚本：

- `video_probe.py`: 视频技术信息与采样计划
- `extract_video_evidence.py`: 提取关键帧、联系表、音轨和证据清单
- `diagnose_metrics.py`: 识别数据冲突并生成投放瓶颈候选
- `record_navigation.py`: 保存已验证的千川网页路径
- `record_learning.py`: 保存预测、实际结果和规则决策

视频证据提取依赖 `ffmpeg` 和 `ffprobe`。

基础安装、项目初始化和指标诊断仅依赖 Python 3.10+。

## 能做与不能做

能做：

- 标准化投放数据、发现口径冲突
- 定位素材、承接、成交、退款和利润瓶颈
- 为视频生成可复核的视觉证据包
- 形成带置信度、止损和回滚条件的建议
- 记录已验证网页路径和投放经验

不能做：

- 在没有账户数据时保证爆量
- 代替平台官方规则和财务核算
- 在未经确认时自动修改预算、ROI、出价或计划状态

## Safety

- 不保证素材或计划一定爆量。
- 不应仅凭单一 CTR、支付 ROI 或创作者经验做预算决策。
- 修改预算、ROI 目标、出价、状态、商品、素材绑定等动作前，应由用户确认。
- 不要保存 cookie、token、密码、客户隐私或账户凭证。
- 使用者必须遵守平台规则、广告法规及所在地区法律。

## Status

这是一个可持续校准的专家工作流，不是完成训练的通用预测模型。素材评分应结合具体账户、产品、流量模式、净 ROI 和退款结果进行校准。

## License

MIT

## 官方资料

- [OpenAI Agent Skills catalog](https://github.com/openai/skills)
- [Agent Skills specification](https://agentskills.io/specification)
- [抖音电商官方学习中心](https://school.jinritemai.com/)
- [巨量引擎商业开放平台](https://open.oceanengine.com/)
