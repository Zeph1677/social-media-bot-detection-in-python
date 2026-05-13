# BISM3206 Check 1 Step-by-Step 准备稿（中英结合）

## 文档目的 Purpose
这份文档用于我在 Week 11 进行 Progress Check 1 的逐步讲解。
This document is my step-by-step script for Week 11 Progress Check 1.

范围 Scope:
- Data Exploration and Non-text Data Preparation
- Text Preparation

不包含 Not included:
- Feature Generation
- Model Building and Evaluation

## 文件位置 File Map
- Notebook: [Code/49109706_PC1.ipynb](Code/49109706_PC1.ipynb)
- Report (Check 1): [Paper/49109706.tex](Paper/49109706.tex)
- Exported tables/text: [Code/report_outputs](Code/report_outputs)
- Exported datasets: [Code/artifacts](Code/artifacts)

## 逐步操作 + 逐步讲解 Step-by-Step Execution + Speaking

### Step 1: 打开项目并确认范围 Confirm scope
我做什么 What I do:
- 打开 [Code/49109706_PC1.ipynb](Code/49109706_PC1.ipynb)。
- 明确说明本次是 Check 1 only。

我怎么说 What I say:
- 中文: 这次我只展示 Check 1，包括数据探索、非文本清洗和文本预处理。
- English: Today I only present Check 1, focusing on exploration, non-text cleaning, and text preparation.

### Step 2: 运行环境与路径单元 Run setup/path cell
我做什么 What I do:
- 运行 Notebook 第 2 个代码单元。
- 检查输出路径是否都在 Process check 文件夹内。

我怎么说 What I say:
- 中文: 我在代码里做了路径约束，所有图表、CSV、文本都强制输出到本项目目录。
- English: I enforced project-root paths so every figure, CSV, and text output stays inside this Process check folder.

### Step 3: 读取原始数据 Load raw data
我做什么 What I do:
- 运行数据加载单元，展示 shape、head、columns。
- 展示导出文件 [Code/report_outputs/pc1_raw_profile.csv](Code/report_outputs/pc1_raw_profile.csv)。

我怎么说 What I say:
- 中文: 我先读取原始 Excel，并保留原始文件不被修改，先做基础画像。
- English: I first load the original Excel without modifying the source file and build an initial profile.

### Step 4: 非文本清洗与类型转换 Clean non-text fields
我做什么 What I do:
- 运行清洗单元：去异常列、标准化字段、转换数值类型、过滤目标标签为 Human/Bot。
- 展示 [Code/report_outputs/pc1_cleaned_target_counts.csv](Code/report_outputs/pc1_cleaned_target_counts.csv)。

我怎么说 What I say:
- 中文: 我完成了结构化字段清洗，保证标签只有 Human 和 Bot，并让数据类型可用于后续分析。
- English: I cleaned structured fields, restricted labels to Human/Bot, and aligned data types for reliable analysis.

### Step 5: 目标分布与缺失值诊断 Analyze target and missing values
我做什么 What I do:
- 运行目标分布与缺失值单元，展示两张核心图。
- 展示 [Code/report_outputs/pc1_missing_values_all.csv](Code/report_outputs/pc1_missing_values_all.csv)。

我怎么说 What I say:
- 中文: 我确认类别分布接近平衡，并识别了高缺失字段，为下一阶段建模处理做准备。
- English: I verified near-balanced classes and identified high-missing fields as evidence for later modeling decisions.

### Step 6: 数值特征 EDA Run numerical EDA
我做什么 What I do:
- 运行数值 EDA 单元，展示箱线图和均值对比图。
- 展示 [Code/report_outputs/pc1_numeric_summary_by_class.csv](Code/report_outputs/pc1_numeric_summary_by_class.csv)。

我怎么说 What I say:
- 中文: 我比较了 Human 和 Bot 在行为数值特征上的分布差异，初步看到可学习信号。
- English: I compared Human vs Bot numerical behavior distributions and observed early separability signals.

### Step 7: 文本预处理与文本诊断 Run text preparation
我做什么 What I do:
- 运行文本单元：clean_text、小写化、去 URL/@、去噪声。
- 展示清洗后文本和长度统计。
- 展示 [Code/report_outputs/pc1_top_words.csv](Code/report_outputs/pc1_top_words.csv)。

我怎么说 What I say:
- 中文: 文本已经转换为 token-ready 形态，并补充长度特征用于后续特征工程。
- English: The text is transformed into a token-ready format, and length-based diagnostics are added for future feature engineering.

### Step 8: 展示最终就绪面板 Show readiness summary
我做什么 What I do:
- 运行最后一个 readiness 单元。
- 展示 [Code/report_outputs/pc1_readiness_summary.csv](Code/report_outputs/pc1_readiness_summary.csv)。

我怎么说 What I say:
- 中文: 到这里 Check 1 两个评分点都已完成，并且每一步都有可追溯文件证据。
- English: At this point, both Check 1 rubric items are completed, and every step is backed by traceable evidence files.

## 我可快速展示的证据 Quick Evidence List
- [Code/report_outputs/pc1_raw_profile.csv](Code/report_outputs/pc1_raw_profile.csv)
- [Code/report_outputs/pc1_cleaned_target_counts.csv](Code/report_outputs/pc1_cleaned_target_counts.csv)
- [Code/report_outputs/pc1_missing_values_all.csv](Code/report_outputs/pc1_missing_values_all.csv)
- [Code/report_outputs/pc1_numeric_summary_by_class.csv](Code/report_outputs/pc1_numeric_summary_by_class.csv)
- [Code/report_outputs/pc1_text_length_stats_by_class.csv](Code/report_outputs/pc1_text_length_stats_by_class.csv)
- [Code/report_outputs/pc1_top_words.csv](Code/report_outputs/pc1_top_words.csv)
- [Code/artifacts/pc1_cleaned_dataset.csv](Code/artifacts/pc1_cleaned_dataset.csv)
- [Code/artifacts/pc1_dataset_with_text_features.csv](Code/artifacts/pc1_dataset_with_text_features.csv)

## Check 1 结束话术 Final Closing Lines
- 中文: 我的 Check 1 已完成数据探索、非文本数据准备和文本准备，后续将进入特征工程与建模评估。
- English: My Check 1 is complete for exploration, non-text preparation, and text preparation; next I will proceed to feature generation and model evaluation.

## 讲解前最后检查 Final Pre-check
- Notebook 关键单元已成功运行。
- 关键图表和 CSV 文件已生成。
- Report 与 Notebook 结论一致。
- 现场明确声明本次仅为 Check 1 范围。
