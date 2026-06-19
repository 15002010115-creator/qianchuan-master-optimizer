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

## Installation

将 `qianchuan-master-optimizer` 目录复制到：

```text
~/.codex/skills/qianchuan-master-optimizer
```

重启 Codex 后使用：

```text
使用 $qianchuan-master-optimizer 分析这批素材，判断哪些值得测试，并给出止损线。
```

## Structure

```text
qianchuan-master-optimizer/
  SKILL.md
  agents/openai.yaml
  references/
  scripts/
  tests/
```

主要脚本：

- `video_probe.py`: 视频技术信息与采样计划
- `extract_video_evidence.py`: 提取关键帧、联系表、音轨和证据清单
- `diagnose_metrics.py`: 识别数据冲突并生成投放瓶颈候选
- `record_navigation.py`: 保存已验证的千川网页路径
- `record_learning.py`: 保存预测、实际结果和规则决策

视频证据提取依赖 `ffmpeg` 和 `ffprobe`。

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
