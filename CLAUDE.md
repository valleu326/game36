# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

36点游戏 — 用4个数字通过加减乘除算出36的益智游戏。纯前端单文件，浏览器直接打开即可运行。

## 运行方式

- 游戏：浏览器打开 `game36.html`，无需构建或安装依赖
- 求解器：`python solve36.py`，交互模式输入数字

## 架构要点

**game36.html** — 单文件包含 HTML/CSS/JS 三部分：

- 分数使用分子/分母精确计算（`num`/`den`），避免浮点精度问题
- 5种括号结构穷举所有运算顺序（与 solve36.py 中的5种结构一一对应）
- 难度分级由 `analyze()` 决定：遍历所有解法，取最高 tier（3=容易无除法，2=一般有除法但中间整数，1=困难需要分数或最后一步大数相除）
- `canReach()` 递归搜索用于提示功能，判断某状态能否到达36
- `permute()` 生成所有数字排列，`calc()` 处理单步运算
- 已删除未使用的 `solve()` 函数（JS版），命令行求解用 solve36.py

**solve36.py** — Python 求解器，使用 `fractions.Fraction` 精确计算，逻辑与 JS 版 `analyze()` 共享相同的5种括号结构。
