# 施工安全风险评估报告编制 Skill

一个 WorkBuddy Skill，用于编制公路水运/市政桥梁、路堑高边坡、两区三厂等工程的施工安全风险评估报告。

## 能做什么

- 区分「总体风险评估」与「专项风险评估」两条主线，自动选择对应章节骨架。
- 提供主控因素判识法、指标体系法、LEC 法、风险矩阵法的方法说明与等级阈值。
- 内置 16 类标准表格字段、风险源辨识表、控制措施库与成稿校验清单。
- 附带 `risk_calc.py`，可快速计算 LEC 分值、总体评估等级与风险矩阵等级。

## 章节大纲来源

提炼自 5 份送审实例报告：

- 河源紫金至江东新区高速公路先行标施工安全总体风险评估报告
- 京港澳高速深圳段改扩建 TJ3 合同段施工安全专项风险评估
- 黄埔至南沙东部快速通道沙湾水道特大桥施工安全专项风险评估
- 珠海将军山桥梁工程专项风险评估
- 平武高速 TJ5 路堑高边坡施工专项评估

## 目录结构

```
construction-safety-risk-report/
├── SKILL.md                       # 主工作流
├── references/
│   ├── report_outlines.md         # 两类报告完整章节大纲
│   ├── methods_and_tables.md      # 评估方法、阈值、标准表格
│   └── writing_playbook.md        # 常用表述、措施库、常见问题
├── assets/
│   ├── outline_overall.md         # 总体评估章节骨架
│   └── outline_special.md         # 专项评估章节骨架
└── scripts/
    └── risk_calc.py               # 风险计算小工具
```

`construction-safety-risk-report.zip` 是已通过校验的可直接分发安装包。

## 安装

将 `construction-safety-risk-report` 目录放到以下任一位置：

- 用户级：`~/.workbuddy/skills/`
- 项目级：`<项目>/.workbuddy/skills/`

重启 WorkBuddy 后即可通过「施工安全风险评估报告」等触发词调用。

## 计算工具示例

```bash
python scripts/risk_calc.py lec 3 6 15
python scripts/risk_calc.py fr 38 bridge
python scripts/risk_calc.py matrix 4 4
```

## 注意事项

- 风险等级阈值随评估对象与指南版本变化，使用前须核对项目实际采用版本。
- 标准号、年份、桩号、规模等数据必须以项目资料为准，缺失项用 `【待填：…】` 标注。
