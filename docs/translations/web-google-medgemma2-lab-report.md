# web-google-medgemma2-lab-report

Author / 作者 / 作者 / 作者 / 제작자: Google Health

[Original source / 原帖 / 原帖 / 原投稿 / 원문](https://github.com/Google-Health/medgemma/blob/main/notebooks/lab_report_concept_extraction_with_hugging_face.ipynb)
[Archived case / 归档案例 / 歸檔案例 / 収録事例 / 보관 사례](../cases/web-google-medgemma2-lab-report/README.md)


[English](#en) · [简体中文](#zh-cn) · [繁體中文](#zh-tw) · [日本語](#ja) · [한국어](#ko)

## Original / 原文

```text
Laboratory-report concept extraction notebook (MedGemma 2)
```

### Model evidence / 模型依据

```text
Official Google-Health/medgemma notebook titled Lab report concept extraction with MedGemma 2 and Hugging Face. Default model google/medgemma-2-E4B-it.
```

### Original prompt / 原始提示词

```text
### Task:
Analyze the provided laboratory report page image(s) and digitize the document into structured JSON adhering strictly to the schema provided in the system instruction. Extract all report metadata and every individual laboratory test row.
```

### Source rights / 来源许可

```text
Notebook source is Apache 2.0; MedGemma weights remain under HAI-DEF terms. 仅出处链接，不本地再托管。MIT 只覆盖本仓库源码。Not a medical device.
```

<a id="en"></a>
## English

AI translation, not human-reviewed. Read the original alongside it; translation does not verify the source or grant reuse rights.

```text
Laboratory-report concept extraction notebook (MedGemma 2)
```

### Method

Official Colab/Hugging Face notebook · document image to structured JSON

### Verification

Official GitHub notebook HTTP 200 on 2026-12-05 (Beijing) · title and model_id name MedGemma 2 · user prompt published; full system instruction and JSON schema omitted here as a partial excerpt · not re-run

### Model evidence (translation)

```text
Official Google-Health/medgemma notebook titled Lab report concept extraction with MedGemma 2 and Hugging Face. Default model google/medgemma-2-E4B-it.
```

### Published prompt (translation)

```text
### Task:
Analyze the provided laboratory report page image(s) and digitize the document into structured JSON adhering strictly to the schema provided in the system instruction. Extract all report metadata and every individual laboratory test row.
```

<a id="zh-cn"></a>
## 简体中文

AI 译文，未经人工审校。请对照原文阅读；翻译不等于核实来源，也不授予再利用许可。

```text
化验单概念抽取笔记本（MedGemma 2）
```

### 做法

官方 Colab/Hugging Face 笔记本 · 由文档图像抽出结构化 JSON

### 核验状态

2026-12-05（北京时间）打开官方 GitHub 笔记本，HTTP 200 · 标题与 model_id 写明 MedGemma 2 · 用户提示词已公开；完整系统指令与 JSON schema 仅作部分摘录 · 未复测

### 模型依据（译文）

```text
官方 Google-Health/medgemma 笔记本，标题为 Lab report concept extraction with MedGemma 2 and Hugging Face。默认模型 google/medgemma-2-E4B-it。
```

### 公开提示词（译文）

```text
### 任务：
分析所给化验单页图像，并严格按系统指令中的 schema 把文档数字化为结构化 JSON。提取全部报告元数据与每一条检验行。
```

<a id="zh-tw"></a>
## 繁體中文

AI 譯文，未經人工審校。請對照原文閱讀；翻譯不等於核實來源，也不授予再利用許可。

```text
化驗單概念抽取筆記本（MedGemma 2）
```

### 做法

官方 Colab/Hugging Face 筆記本 · 由文件影像抽出結構化 JSON

### 核驗狀態

2026-12-05（北京時間）打開官方 GitHub 筆記本，HTTP 200 · 標題與 model_id 寫明 MedGemma 2 · 使用者提示詞已公開；完整系統指令與 JSON schema 僅作部分摘錄 · 未重現

### 模型依據（譯文）

```text
官方 Google-Health/medgemma 筆記本，標題為 Lab report concept extraction with MedGemma 2 and Hugging Face。預設模型 google/medgemma-2-E4B-it。
```

### 公開提示詞（譯文）

```text
### 任務：
分析所給化驗單頁影像，並嚴格依系統指令中的 schema 把文件數位化為結構化 JSON。擷取全部報告中繼資料與每一條檢驗列。
```

<a id="ja"></a>
## 日本語

AI 翻訳であり、人による校閲は未実施です。原文と併せてお読みください。翻訳は出典の検証や再利用の許諾を意味しません。

```text
検査報告書の概念抽出ノートブック（MedGemma 2）
```

### 制作方法

公式の Colab/Hugging Face ノートブック · 文書画像から構造化 JSON へ

### 検証状況

2026-12-05（北京時間）に公式 GitHub ノートブックを開き HTTP 200 · タイトルと model_id が MedGemma 2 · ユーザープロンプトは公開。システム指示と JSON スキーマは部分引用 · 再実行なし

### モデルの根拠（翻訳）

```text
公式 Google-Health/medgemma ノートブック、題名 Lab report concept extraction with MedGemma 2 and Hugging Face。既定モデル google/medgemma-2-E4B-it。
```

### 公開プロンプト（翻訳）

```text
### タスク：
提供された検査報告書のページ画像を分析し、システム指示のスキーマに厳密に従って文書を構造化 JSON に数字化する。報告書のメタデータと個々の検査行をすべて抽出する。
```

<a id="ko"></a>
## 한국어

사람의 검수를 거치지 않은 AI 번역입니다. 원문과 함께 읽어 주세요. 번역은 출처 검증이나 재사용 허가를 의미하지 않습니다.

```text
검사 보고서 개념 추출 노트북(MedGemma 2)
```

### 제작 방법

공식 Colab/Hugging Face 노트북 · 문서 이미지에서 구조화 JSON 추출

### 검증 상태

2026-12-05(베이징)에 공식 GitHub 노트북을 열었고 HTTP 200 · 제목과 model_id가 MedGemma 2 · 사용자 프롬프트는 공개됨. 전체 시스템 지시와 JSON 스키마는 부분 인용 · 재실행하지 않음

### 모델 근거 (번역)

```text
공식 Google-Health/medgemma 노트북, 제목 Lab report concept extraction with MedGemma 2 and Hugging Face. 기본 모델 google/medgemma-2-E4B-it.
```

### 공개 프롬프트 (번역)

```text
### 작업:
제공된 검사 보고서 페이지 이미지를 분석하고, 시스템 지시의 스키마를 엄격히 따라 문서를 구조화 JSON으로 数字化한다. 모든 보고서 메타데이터와 개별 검사 행을 추출한다.
```
