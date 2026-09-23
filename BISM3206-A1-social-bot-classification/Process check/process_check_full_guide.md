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
- English: Today I only present Check 1, focusing on exploration, non-text preparation, and text preparation.

### Step 2: Notebook Setup（路径与输出约束）Run setup/path cell

我做什么 What I do:

- 运行 Notebook 第 2 个代码单元。
- 检查 `workspace_root`、`figure_dir`、`artifact_dir`、`report_output_dir` 输出。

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

- 运行清洗单元：去 `Unnamed` 列、标准化文本字段、二元字段归一化、数值列转 numeric、过滤目标标签为 Human/Bot。
- 展示 [Code/report_outputs/pc1_cleaned_target_counts.csv](Code/report_outputs/pc1_cleaned_target_counts.csv) 和 [Code/report_outputs/pc1_cleaning_summary.csv](Code/report_outputs/pc1_cleaning_summary.csv)。

我怎么说 What I say:

- 中文: 我完成了结构化字段清洗，保证标签只有 Human 和 Bot，并让数据类型可用于后续分析。
- English: I cleaned structured fields, restricted labels to Human/Bot, and aligned data types for reliable analysis.

### Step 5: 缺失值与类别分布诊断 Analyze target and missing values

我做什么 What I do:

- 运行目标分布与缺失值单元，展示类别分布、清洗前高缺失字段、清洗前后缺失总量对比图。
- 展示 [Code/report_outputs/pc1_target_distribution.csv](Code/report_outputs/pc1_target_distribution.csv) 和 [Code/report_outputs/pc1_missing_values_all.csv](Code/report_outputs/pc1_missing_values_all.csv)。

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

### Step 7: 类别 + 文本探索与文本准备 Run categorical/text EDA and text preparation

我做什么 What I do:

- 运行类别字段分布分析（例如 Tweet_Type、Tweet_Source、Tweet_Attachments、Tweet_Has_Geo_Info）。
- 运行文本单元：`clean_text`（小写化、去 URL/@、去噪声）、生成 `Clean_Tweet_Text`、`Tweet_Char_Length`、`Tweet_Word_Count`。
- 展示 [Code/report_outputs/pc1_text_length_stats_by_class.csv](Code/report_outputs/pc1_text_length_stats_by_class.csv) 和 [Code/report_outputs/pc1_top_words.csv](Code/report_outputs/pc1_top_words.csv)。

我怎么说 What I say:

- 中文: 文本已经转换为 token-ready 形态，并补充长度特征用于后续特征工程。
- English: The text is transformed into a token-ready format, and length-based diagnostics are added for future feature engineering.

重点讲解版本 Focused explanation script:

- 中文（先说目标）: 这一段的目标是证明两件事：第一，类别字段与标签存在结构差异；第二，文本已经被清洗到可直接做特征工程的状态。
- 中文（再说方法）: 我先用分类字段做按类占比图，观察 Human 和 Bot 在来源、附件和地理信息上的分布差异；然后用统一清洗函数处理 Tweet_Text，去掉 URL、@提及和噪声字符，保留有效词。
- 中文（最后说证据）: 证据文件分别是 `pc1_categorical_top_values.csv`、`pc1_text_length_stats_by_class.csv` 和 `pc1_top_words.csv`，它们对应“类别差异”“文本长度统计”“高频词结构”三类结论。
- 中文（收束到评分点）: 这一段直接支撑 Check 1 的 Text Preparation，并为后续特征工程提供可追溯输入。

- English (goal): In this section, I demonstrate two outcomes: categorical fields show class-level differences, and tweet text is cleaned into a feature-ready format.
- English (method): First, I compare class proportions across key categorical fields. Then I apply one consistent `clean_text` pipeline to remove URLs, mentions, and noise while retaining meaningful tokens.
- English (evidence): The core evidence files are `pc1_categorical_top_values.csv`, `pc1_text_length_stats_by_class.csv`, and `pc1_top_words.csv`, covering category structure, text-length diagnostics, and lexical patterns.
- English (rubric link): This directly addresses Text Preparation in Check 1 and provides traceable inputs for later feature engineering.

### Step 8: 完成度总结（Completed Work Summary）Show readiness summary

我做什么 What I do:

- 运行 `Completed Work Summary` 单元，展示两项 rubric 对应证据。
- 展示 [Code/report_outputs/pc1_readiness_summary.csv](Code/report_outputs/pc1_readiness_summary.csv) 与 [Code/report_outputs/pc1_key_checkpoints.txt](Code/report_outputs/pc1_key_checkpoints.txt)。

我怎么说 What I say:

- 中文: 到这里 Check 1 两个评分点都已完成，并且每一步都有可追溯文件证据。
- English: At this point, both Check 1 rubric items are completed, and every step is backed by traceable evidence files.

### Step 9: Section 6 补充（数值缺失值高斯式填补）Optional Gaussian-style imputation

我做什么 What I do:

- 运行 `6. Missing Value Imputation` 单元（`IterativeImputer` + `BayesianRidge`）。
- 展示 [Code/report_outputs/pc1_gaussian_imputation_summary.csv](Code/report_outputs/pc1_gaussian_imputation_summary.csv)、[Code/report_outputs/pc1_gaussian_missing_before.csv](Code/report_outputs/pc1_gaussian_missing_before.csv)、[Code/report_outputs/pc1_gaussian_missing_after.csv](Code/report_outputs/pc1_gaussian_missing_after.csv)。

我怎么说 What I say:

- 中文: 这部分是补充说明，我额外尝试了多元高斯式的数值缺失值填补，但它不是 Check 1 的核心评分内容。
- English: This is an additional supplement. I also tested Gaussian-style multivariate imputation for numeric missing values, but it is not part of the core Check 1 rubric.

## 我可快速展示的证据 Quick Evidence List

- [Code/report_outputs/pc1_raw_profile.csv](Code/report_outputs/pc1_raw_profile.csv)
- [Code/report_outputs/pc1_cleaned_target_counts.csv](Code/report_outputs/pc1_cleaned_target_counts.csv)
- [Code/report_outputs/pc1_cleaning_summary.csv](Code/report_outputs/pc1_cleaning_summary.csv)
- [Code/report_outputs/pc1_missing_values_all.csv](Code/report_outputs/pc1_missing_values_all.csv)
- [Code/report_outputs/pc1_target_distribution.csv](Code/report_outputs/pc1_target_distribution.csv)
- [Code/report_outputs/pc1_numeric_summary_by_class.csv](Code/report_outputs/pc1_numeric_summary_by_class.csv)
- [Code/report_outputs/pc1_text_length_stats_by_class.csv](Code/report_outputs/pc1_text_length_stats_by_class.csv)
- [Code/report_outputs/pc1_top_words.csv](Code/report_outputs/pc1_top_words.csv)
- [Code/report_outputs/pc1_readiness_summary.csv](Code/report_outputs/pc1_readiness_summary.csv)
- [Code/report_outputs/pc1_key_checkpoints.txt](Code/report_outputs/pc1_key_checkpoints.txt)
- [Code/report_outputs/pc1_gaussian_imputation_summary.csv](Code/report_outputs/pc1_gaussian_imputation_summary.csv)
- [Code/artifacts/pc1_cleaned_dataset.csv](Code/artifacts/pc1_cleaned_dataset.csv)
- [Code/artifacts/pc1_dataset_with_text_features.csv](Code/artifacts/pc1_dataset_with_text_features.csv)
- [Code/artifacts/pc1_gaussian_imputed_dataset.csv](Code/artifacts/pc1_gaussian_imputed_dataset.csv)

## Check 1 结束话术 Final Closing Lines

- 中文: 我的 Check 1 已完成数据探索、非文本数据准备和文本准备，后续将进入特征工程与建模评估。
- English: My Check 1 is complete for exploration, non-text preparation, and text preparation; next I will proceed to feature generation and model evaluation.

补充说明 Optional note:

- 中文: Notebook 末尾还加入了一个数值缺失值的高斯式补充实验，但我会明确说明这不是 Check 1 的主体部分。
- English: The notebook also contains a supplementary Gaussian-style numeric imputation block at the end, and I will clearly state that it is not the main part of Check 1.

## 讲解前最后检查 Final Pre-check

- Notebook 关键单元已成功运行。
- 关键图表和 CSV 文件已生成。
- Report 与 Notebook 结论一致。
- 现场明确声明本次仅为 Check 1 范围。
