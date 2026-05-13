# BISM3206 Process Check 中文要求清单（严格对齐 Rubric）

本文档把评分细则转成可执行检查项，方便你在 Week 11 和 Week 12 的 Process Check 里快速展示。

## 1. 这份作业在做什么（你要先讲清楚）

1. 任务类型：二分类（Human vs Bot）。
2. 数据规模：22,955 条样本。
3. 输入信息：文本字段 + 非文本结构化字段（行为、互动、来源等）。
4. 目标：构建一个可复现、可解释、可用于业务筛查的 Bot 识别模型。

## 2. 你目前算了什么（可以直接在检查时讲）

1. 数据质量计算：标签分布、缺失值数量和比例、重复值检查。
2. 描述性统计：按类别计算数值特征均值/中位数/标准差。
3. 文本处理：清洗文本并做 TF-IDF 向量化。
4. 特征工程：将原始列扩展到 34 列（包含文本结构特征和行为特征）。
5. 模型训练：Baseline Logistic、Enhanced Logistic、Linear SVM 对比。
6. 模型评估：Accuracy、Precision、Recall、F1、ROC-AUC、混淆矩阵、ROC 曲线。

当前关键结果（用于口头说明）：

1. Cross-validated F1: 0.6427
2. Test Accuracy: 0.6504
3. Test Precision: 0.6464
4. Test Recall: 0.6585
5. Test F1: 0.6524
6. Test ROC-AUC: 0.7087

## 3. Process Check 通用硬规则

1. 必须参加自己分配的 tutorial 时间。
2. 每次检查只给 3-4 分钟，重点是“证据链”而不是完整讲故事。
3. Tutor 只核验是否达到最低要求，不会现场给最终分。
4. 若缺席某次检查，后续即使做到 Very Good，也可能无法拿对应项满分。

## 4. Progress Check 1（Week 11）

### 4.1 覆盖评分项

1. Data Exploration and Non-text Data Preparation
2. Text Preparation

### 4.2 最低展示要求（Satisfactory 门槛）

1. 数据从原始文件正确读入（导入前未手改原始文件）。
2. 完成基础数据画像：shape、列名、目标分布、缺失情况。
3. 完成基础清洗：
   1. 类型处理
   2. 重复值检查
   3. 非法标签处理
4. 完成基础文本预处理（Tweet_Text）：
   1. 小写化
   2. URL/mention/噪声处理
   3. 形成可建模文本列
5. 至少展示 2 个图/表，并给出简短解释（不能只贴图）。

### 4.3 Tutor 快速验收证据

1. Notebook 对应单元能运行且无报错。
2. 清洗后 dataframe 存在并被后续分析使用。
3. 有缺失值汇总表。
4. 有目标分布图或表。
5. 有文本清洗函数或清洗代码并实际调用。

### 4.4 3-4 分钟讲解模板（中文）

1. 20-30 秒：问题定义与目标变量。
2. 60-90 秒：做了哪些数据质量检查与清洗。
3. 60 秒：文本预处理步骤及其必要性。
4. 30-45 秒：一条 EDA 关键洞察（例如类间行为差异）。
5. 15 秒：说明已准备进入特征工程阶段。

## 5. Progress Check 2（Week 12）

### 5.1 覆盖评分项

1. Feature Generation
2. Model Building and Evaluation

### 5.2 最低展示要求（Satisfactory 门槛）

1. 至少新增 1 个特征（不只是原始列复用）。
2. 至少 1 个 baseline 模型训练正确。
3. 至少报告基础分类指标（最低 Accuracy + F1，最好包含 Precision/Recall/ROC-AUC）。
4. 训练/验证逻辑清晰（train-test split 或 cross-validation）。
5. 结果有解释，不是只打印数字。

### 5.3 Tutor 快速验收证据

1. 数据中可见新增特征列。
2. 建模单元可运行无错误。
3. 至少 1 个评估图或表（混淆矩阵或 ROC）。
4. 有模型比较（两模型）或同模型前后改进比较。
5. 明确说出特征工程是否带来性能提升。

### 5.4 3-4 分钟讲解模板（中文）

1. 60 秒：新增了什么特征，为什么这些特征有业务意义。
2. 60 秒：用了什么模型、为什么这样设定。
3. 60 秒：关键指标是什么、对 Human/Bot 识别意味着什么。
4. 30-45 秒：一个局限 + 一个改进决策（阈值或特征层面）。

## 6. 严格提交前闸门（Final 前必须全是 Yes）

1. Notebook 从头到尾可运行，无报错。
2. 报告中的数字与 Notebook/导出文件完全一致。
3. 报告中每张图都能在 Notebook 追溯来源。
4. 报告是管理型写作（业务解释为主，不贴代码）。
5. 提交文件命名符合学号规范。
6. 词数在老师要求区间内，并与封面词数一致。

## 8. 你可以直接背的开场白（30 秒）

“这份作业是一个 Human/Bot 二分类项目。我先做了数据质量检查和文本预处理，再进行特征工程，把建模列扩展到 34 列。模型方面我比较了 baseline logistic、enhanced logistic 和 linear SVM，最终选 enhanced logistic。当前测试结果是 F1 0.6524、ROC-AUC 0.7087，定位为业务筛查模型，不直接用于自动封禁。”

# BISM3206 Process Check Requirements (Aligned to Rubric)

This document translates the rubric into concrete, checkable requirements for Progress Check 1 and Progress Check 2.

## 1. Core Rules (Must Read)

1. You must attend your allocated tutorial slot.
2. Each process check is a short 3-4 minute walkthrough.
3. Tutors verify minimum expectations only (they do not give final grade estimates).
4. If you miss a process check and your relevant criteria are later judged Very Good, you are not eligible for full marks.

## 2. Progress Check 1 (Week 11)

### 2.1 Scope

Criteria covered:

1. Data Exploration and Non-text Data Preparation
2. Text Preparation

### 2.2 Minimum Requirements to Show (Satisfactory-level target)

1. Data loaded correctly from original assignment file (no manual edits to source file before import).
2. Basic dataset profiling completed:

- shape, column names, target distribution, missing values.

3. Basic cleaning completed:

- data type checks/conversion where needed,
- duplicates checked,
- invalid target labels handled.

4. Essential text preparation demonstrated on Tweet_Text:

- lowercase,
- URL/mention/noise handling,
- token-ready cleaned text column.

5. At least 2 supporting visuals/tables presented and briefly interpreted.

### 2.3 Evidence Checklist (what tutor should see quickly)

1. Notebook runs through preprocessing cells without errors.
2. Cleaned dataframe exists and is used for later analysis.
3. A missing-value summary table exists.
4. A target-class distribution figure/table exists.
5. A text-preparation function/cell is present and applied.

### 2.4 3-4 Minute Talk Track (recommended)

1. Problem and target definition (20-30 sec).
2. Data quality checks and what was cleaned (60-90 sec).
3. Text preparation steps and why they are needed (60 sec).
4. One key insight from EDA visuals (30-45 sec).
5. Confirm notebook is ready for feature generation next (15 sec).

## 3. Progress Check 2 (Week 12)

### 3.1 Scope

Criteria covered:

1. Feature Generation
2. Model Building and Evaluation

### 3.2 Minimum Requirements to Show (Satisfactory-level target)

1. At least one new feature is generated beyond raw columns.
2. A valid baseline model is trained correctly.
3. Model evaluated with basic classification metrics (at minimum: Accuracy and F1; preferably Precision/Recall/ROC-AUC too).
4. Train/test split or cross-validation logic is clear and reproducible.
5. Results are interpreted briefly (not just printed outputs).

### 3.3 Evidence Checklist (what tutor should see quickly)

1. New feature columns visible in dataframe.
2. Modeling pipeline/code cell executes without error.
3. At least one evaluation table/figure exists (e.g., confusion matrix or ROC).
4. A comparison exists between at least two models OR one model before/after improvement.
5. A short statement explains whether feature generation improved performance.

### 3.4 3-4 Minute Talk Track (recommended)

1. What new features were created and why (60 sec).
2. Which model(s) were built and with what setup (60 sec).
3. Main metrics and what they mean for Human vs Bot detection (60 sec).
4. One limitation and one improvement decision (30-45 sec).

## 4. Strict Submission-Readiness Gate (before final submission)

1. Notebook can run end-to-end without errors.
2. Report numbers match notebook outputs exactly.
3. Visuals in report are all traceable to notebook outputs.
4. Report includes concise business-facing interpretation (not code-heavy writing).
5. File names follow required student-ID naming convention.

## 5. Quick Self-Assessment Grid

Mark each as Yes/No before tutorial:

### Progress Check 1

- [ ] Basic non-text EDA completed
- [ ] Basic data cleaning completed
- [ ] Text preparation function implemented and applied
- [ ] At least 2 interpreted visuals/tables prepared
- [ ] Notebook cells for this stage run without error

### Progress Check 2

- [ ] At least 1 engineered feature created
- [ ] Baseline model built correctly
- [ ] Evaluation metrics reported and interpreted
- [ ] Model comparison or improvement evidence shown
- [ ] Notebook cells for this stage run without error
