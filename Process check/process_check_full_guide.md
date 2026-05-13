# BISM3206 Check 1 准备说明（我的当前准备）

## 我这份文档的目的
用于我在 Week 11 做 Progress Check 1 时的讲解准备。

本次只覆盖：
- Data Exploration and Non-text Data Preparation
- Text Preparation

本次不覆盖：
- Feature Generation
- Model Building and Evaluation

## 我的当前材料位置
- Notebook: [Code/49109706_PC1.ipynb](Code/49109706_PC1.ipynb)
- 报告（Check 1 版）: [Paper/49109706.tex](Paper/49109706.tex)
- Check 1 输出目录: [Code/report_outputs](Code/report_outputs)
- Check 1 数据产物目录: [Code/artifacts](Code/artifacts)

## Check 1 我需要满足的事项
- 正确读取原始数据文件，不修改源文件。
- 完成基础数据画像：shape、列名、标签分布、缺失值。
- 完成非文本清洗：类型处理、重复值检查、非法标签处理。
- 完成文本预处理：小写化、URL/mention/noise 清理、生成可建模文本列。
- 至少展示 2 个图或表，并给出解释。

## 我已经完成的准备（可直接说）
- 已固定路径，所有文件都写在 Process check 文件夹内。
- 已完成字段清理、类型转换、重复值检查、标签规范化（仅 Human/Bot）。
- 已输出目标分布、缺失值统计及图表。
- 已完成数值特征与分类特征 EDA 图表。
- 已完成文本清洗并生成 Clean_Tweet_Text。
- 已输出文本长度统计与高频词结果。
- 已生成 Check 1 readiness 汇总结果。

## 我讲解时可展示的关键证据
- 原始画像: [Code/report_outputs/pc1_raw_profile.csv](Code/report_outputs/pc1_raw_profile.csv)
- 清洗后标签统计: [Code/report_outputs/pc1_cleaned_target_counts.csv](Code/report_outputs/pc1_cleaned_target_counts.csv)
- 缺失值总表: [Code/report_outputs/pc1_missing_values_all.csv](Code/report_outputs/pc1_missing_values_all.csv)
- 数值统计表: [Code/report_outputs/pc1_numeric_summary_by_class.csv](Code/report_outputs/pc1_numeric_summary_by_class.csv)
- 文本长度统计: [Code/report_outputs/pc1_text_length_stats_by_class.csv](Code/report_outputs/pc1_text_length_stats_by_class.csv)
- 高频词统计: [Code/report_outputs/pc1_top_words.csv](Code/report_outputs/pc1_top_words.csv)
- 清洗后数据: [Code/artifacts/pc1_cleaned_dataset.csv](Code/artifacts/pc1_cleaned_dataset.csv)
- 含文本列数据: [Code/artifacts/pc1_dataset_with_text_features.csv](Code/artifacts/pc1_dataset_with_text_features.csv)

## 我的 3-4 分钟讲解稿（第一人称）

### 开场（20-30秒）
这是一个 Human vs Bot 的二分类任务，数据共 22,955 条。当前我展示的是 Check 1 准备，只包含数据探索、非文本清洗和文本预处理，不包含建模和评估。

### 数据质量与非文本清洗（60-90秒）
我先从原始 Excel 读取数据，检查数据规模和字段。之后统一列名、完成类型转换、移除异常列，并检查重复值。标签方面我严格保留 Human 和 Bot 两类，确保后续分析的数据基础一致可靠。

### 目标分布与缺失值（30-45秒）
我输出了目标类别分布和缺失值统计。类别分布接近均衡。缺失值上，Average_Quote_Count 和 Tweet_Has_Geo_Info 缺失较高，我在 Check 1 已经完整记录并可视化，为 Check 2 建模时的处理策略做准备。

### 文本预处理（60秒）
文本部分我实现了清洗函数：小写化、去 URL、去 @提及、去符号噪声、规范空格，得到 Clean_Tweet_Text。然后我补充了 Tweet_Char_Length 和 Tweet_Word_Count 两个文本诊断特征，并输出高频词，验证文本已达到 token-ready 状态。

### 收尾（30-45秒）
综合图表看，类间在部分行为特征和文本统计上有可见差异，说明后续建模有可学习信号。基于这些证据，我认为当前已满足 Check 1 的核心要求。

## 我在讲解前的最后检查清单
- Notebook 关键单元可运行。
- 需要用到的图表和 CSV 已生成。
- 报告内容与 Notebook 结果一致。
- 明确说明“本次仅 Check 1，不包含模型训练与评估”。
