#!/usr/bin/env python3
"""施工安全风险评估快速计算：LEC 分值、总体评估等级、风险矩阵。"""

import argparse

LEC_LEVELS = [
    (320, "极其危险", "Ⅰ级（重大）", "立即停止作业，整改后重新评估"),
    (160, "高度危险", "Ⅱ级", "制定专项方案并重点管控"),
    (70, "显著危险", "Ⅲ级", "采取措施降低风险"),
    (20, "一般危险", "Ⅳ级", "保持常规管控与监测"),
    (0, "稍有危险", "Ⅴ级/可忽略", "维持日常管理"),
]

FR_THRESHOLDS = {
    "bridge": [(37, "Ⅳ级 重大风险"), (25, "Ⅲ级 较大风险"), (16, "Ⅱ级 一般风险")],
    "slope": [(60, "Ⅳ级 极高风险"), (45, "Ⅲ级 高度风险"), (30, "Ⅱ级 中度风险")],
    "camp": [(60, "Ⅳ级 重大风险"), (45, "Ⅲ级 较大风险"), (30, "Ⅱ级 一般风险")],
}


def lec_level(d):
    for bound, desc, level, action in LEC_LEVELS:
        if d > bound:
            return desc, level, action
    return LEC_LEVELS[-1][1:]


def fr_level(value, kind):
    for bound, label in FR_THRESHOLDS[kind]:
        if value >= bound:
            return label
    return "Ⅰ级 低风险"


def matrix_level(probability, severity):
    score = probability * severity
    if score >= 16:
        return "Ⅳ级 重大风险（不可接受）"
    if score >= 9:
        return "Ⅲ级 较大风险（不期望）"
    if score >= 4:
        return "Ⅱ级 一般风险（可接受需监控）"
    return "Ⅰ级 低风险（可忽略）"


def main():
    parser = argparse.ArgumentParser(description="施工安全风险评估快速计算")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_lec = sub.add_parser("lec", help="LEC 法：D = L × E × C")
    p_lec.add_argument("l", type=float, help="事故发生可能性 L")
    p_lec.add_argument("e", type=float, help="暴露频繁程度 E")
    p_lec.add_argument("c", type=float, help="事故后果 C")

    p_fr = sub.add_parser("fr", help="总体评估指标体系分值定级")
    p_fr.add_argument("value", type=float, help="汇总分值 Fr 或 F")
    p_fr.add_argument("kind", choices=["bridge", "slope", "camp"], help="评估对象类型")

    p_mx = sub.add_parser("matrix", help="风险矩阵：可能性等级 × 后果等级")
    p_mx.add_argument("probability", type=int, help="可能性等级 1-5")
    p_mx.add_argument("severity", type=int, help="后果等级 1-4")

    args = parser.parse_args()
    if args.cmd == "lec":
        d = args.l * args.e * args.c
        desc, level, action = lec_level(d)
        print(f"D = {d:.2f} | {desc} | {level} | {action}")
    elif args.cmd == "fr":
        print(fr_level(args.value, args.kind))
    else:
        print(matrix_level(args.probability, args.severity))


if __name__ == "__main__":
    main()
