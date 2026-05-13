# BISM3206 Process Check 全事项讲解指南（结合你当前版本）

## 文档用途
这份指南把 Process Check 的所有事项整理成可执行清单，并且基于你当前已经完成的材料给出逐条讲解模板。

适用范围：
- Week 11 Progress Check 1
- Week 12 Progress Check 2
- Final 提交前自查

当前证据来源：
- Notebook: [Code/49109706_PC1.ipynb](Code/49109706_PC1.ipynb)
- 报告: [Paper/49109706.tex](Paper/49109706.tex)
- Check 1 导出结果目录: [Code/report_outputs](Code/report_outputs)
- Check 1 产出数据目录: [Code/artifacts](Code/artifacts)

## Process Check 通用规则
- 必须参加自己分配的 tutorial 时间。
- 每次讲解建议控制在 3-4 分钟，重点是“证据链”，不是完整论文复述。
- Tutor 现场通常是核验“是否达到要求”，不是给最终分数。
- 若错过某次 check，后续即使内容完善，也可能影响对应 rubric 项拿满分。

---

## Check 1 需要覆盖的所有事项
Check 1 对应 rubric 两项：
- Data Exploration and Non-text Data Preparation
- Text Preparation

### 你需要展示的证据
- 原始数据正确读入（未手改源数据）。
- 基础画像：shape、列名、标签分布、缺失值概览。
- 非文本清洗：类型处理、重复值检查、非法标签处理。
- 文本预处理：小写化、URL/mention/noise 清理、生成 token-ready 文本列。
- 至少 2 个图/表并给简要解释。

### 你当前已完成情况（可直接讲）
- 数据读取与路径控制已完成，且输出都写入 check 目录内部。
- 清洗后标签只保留 Human/Bot，重复值检查完成。
- 缺失值统计与目标分布图已输出。
- 数值特征、分类特征、文本长度、高频词图表均已输出。
- 文本清洗函数已落地并应用，生成 Clean_Tweet_Text。
- 已有 readiness 汇总表可做结尾展示。

可直接指向的关键文件：
- 初始画像: [Code/report_outputs/pc1_raw_profile.csv](Code/report_outputs/pc1_raw_profile.csv)
- 清洗后标签计数: [Code/report_outputs/pc1_cleaned_target_counts.csv](Code/report_outputs/pc1_cleaned_target_counts.csv)
- 缺失值总表: [Code/report_outputs/pc1_missing_values_all.csv](Code/report_outputs/pc1_missing_values_all.csv)
- 文本统计: [Code/report_outputs/pc1_text_length_stats_by_class.csv](Code/report_outputs/pc1_text_length_stats_by_class.csv)
- 高频词: [Code/report_outputs/pc1_top_words.csv](Code/report_outputs/pc1_top_words.csv)
- 清洗后数据集: [Code/artifacts/pc1_cleaned_dataset.csv](Code/artifacts/pc1_cleaned_dataset.csv)
- 含文本特征数据集: [Code/artifacts/pc1_dataset_with_text_features.csv](Code/artifacts/pc1_dataset_with_text_features.csv)

---

## Check 1 讲解话术（3-4分钟，可直接使用）

### 开场（20-30秒）
这是一个 Human vs Bot 二分类任务，数据规模 22,955 条。Check 1 我只做数据探索、非文本清洗和文本预处理，不涉及模型训练与评估。

### 数据质量与非文本处理（60-90秒）
我先从原始 Excel 读入数据，检查 shape 和字段，然后统一列名与数据类型，删除异常列，检查重复值，并把标签严格限制在 Human 和 Bot 两类。之后我输出了清洗后的标签分布和字段类型，确保后续分析基于一致的数据结构。

### 缺失值与目标分布（30-45秒）
目标类别接近均衡，Human 与 Bot 数量接近。缺失值方面，Average_Quote_Count 和 Tweet_Has_Geo_Info 缺失比例较高，这在后续建模阶段会影响特征可用性，因此我在 Check 1 先完整记录并可视化缺失模式。

### 文本预处理（60秒）
文本部分我实现了清洗函数：统一小写、去 URL、去 @提及、去符号噪声、规范空白，生成 Clean_Tweet_Text。并补充了 Tweet_Char_Length 和 Tweet_Word_Count 两个文本诊断特征，再输出高频词统计，验证文本列已达到 token-ready 状态。

### 一条洞察 + 收尾（30-45秒）
从图上看，类间在行为特征和文本长度分布上有一定差异，说明后续模型有可学习信号。到这里 Check 1 的两项 rubric 已形成完整证据链，我下一步会进入 Check 2 的特征工程和模型评估。

---

## Check 2 需要覆盖的所有事项
Check 2 对应 rubric 两项：
- Feature Generation
- Model Building and Evaluation

### 最低要求
- 至少新增 1 个特征（不是原列复用）。
- 至少 1 个 baseline 模型可训练。
- 至少报告 Accuracy + F1（建议加 Precision/Recall/ROC-AUC）。
- 说明 train-test split 或 cross-validation。
- 对结果做解释，不只是贴数字。

### 建议你按这个结构准备
- 特征工程：文本结构特征 + 行为聚合特征（并解释业务意义）。
- 模型对比：Baseline Logistic、Enhanced Logistic、Linear SVM。
- 指标展示：CV 与测试集指标表、混淆矩阵、ROC 曲线。
- 结论：提升是否来自特征工程，局限是什么，下一步怎么改。

---

## 结合你当前报告版本的说明
你现在的 tex 已精简为 Check 1 范围，结构是：
- Introduction
- Data Exploration
- Text Preparation
- Process Check 1 Summary
- References

对应文件：
- [Paper/49109706.tex](Paper/49109706.tex)

这版非常适合 Week 11 使用。Week 12 前，你可以在此基础上新增 Check 2 的章节，而不需要推翻当前结构。

---

## Final 提交前闸门（所有事项）
- Notebook 从头到尾可运行，无报错。
- 报告数字与 notebook 输出一致。
- 报告每张图可追溯到 notebook 产物。
- 报告以业务解释为主，不贴代码。
- 文件命名符合学号规范。
- 词数与封面词数一致。

建议你在最终提交前再跑一遍：
- [Code/49109706_PC1.ipynb](Code/49109706_PC1.ipynb)
- [Paper/49109706.tex](Paper/49109706.tex)

确保图、表、文本输出全部更新后再导出 PDF。
