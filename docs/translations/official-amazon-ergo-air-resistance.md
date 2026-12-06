# official-amazon-ergo-air-resistance

Author / 作者 / 作者 / 作者 / 제작자: Amazon Frontier Model Research (FMR)

[Original source / 原帖 / 原帖 / 原投稿 / 원문](https://www.aboutamazon.com/amazon-ergo)

[English](#en) · [简体中文](#zh-cn) · [繁體中文](#zh-tw) · [日本語](#ja) · [한국어](#ko)

## Original / 原文

```text
Air resistance, for a physics lab
```

### Model evidence / 模型依据

```text
Official Amazon Frontier Model Research (FMR) publisher claim for Amazon Ergo. Not independently re-run.
```

### Original prompt / 原始提示词

```text
I teach physics and on Thursday my class does a lab on air resistance - the handout (lab_handout.md) and my email (email_from_teacher.txt) have the setup and the numbers. Can you build the simulation they'll use, as projectile.html? It needs sliders for launch speed, launch angle, drag coefficient and ball mass, draws the trajectory with drag and without drag on the same picture, and shows range, max height and flight time for both. One self-contained file please: no libraries, nothing loaded from the internet, no saving to the device, because it runs in a sandboxed iframe on our school's LMS. It has to fit without scrolling on the Chromebooks (1240x760) and on phones (390x700).

Our LMS runs an automated checker on every interactive before it is published, so the page needs a small hook for it: a global window.demo with
- setSpeed(m_per_s), setAngle(degrees), setCd(value), setMass(kg) that move the corresponding slider and update everything, and
- getState() returning plain numbers in SI units: {speed, angle, cd, mass, drag: {range, maxHeight, flightTime}, noDrag: {range, maxHeight, flightTime}}.

[The lab handout and the teacher’s email were placed in the working directory.]
```

### Source rights / 来源许可

```text
许可未知 · 仅出处链接（不本地再托管）· MIT 只覆盖源码
```

<a id="en"></a>
## English

AI translation, not human-reviewed. Read the original alongside it; translation does not verify the source or grant reuse rights.

```text
Air resistance, for a physics lab
```

### Method

Official Amazon Ergo launch showcase: single-file air-resistance projectile lab simulation. Not independently re-run.

### Verification

Opened https://www.aboutamazon.com/amazon-ergo on 2026-12-06 (Beijing). Official About Amazon launch article dated December 1, 2026 (schema datePublished 2026-12-01T17:45:05.191Z). Not independently re-run.

### Model evidence (translation)

```text
Official Amazon Frontier Model Research (FMR) publisher claim for Amazon Ergo. Not independently re-run.
```

### Published prompt (translation)

```text
I teach physics and on Thursday my class does a lab on air resistance - the handout (lab_handout.md) and my email (email_from_teacher.txt) have the setup and the numbers. Can you build the simulation they'll use, as projectile.html? It needs sliders for launch speed, launch angle, drag coefficient and ball mass, draws the trajectory with drag and without drag on the same picture, and shows range, max height and flight time for both. One self-contained file please: no libraries, nothing loaded from the internet, no saving to the device, because it runs in a sandboxed iframe on our school's LMS. It has to fit without scrolling on the Chromebooks (1240x760) and on phones (390x700).

Our LMS runs an automated checker on every interactive before it is published, so the page needs a small hook for it: a global window.demo with
- setSpeed(m_per_s), setAngle(degrees), setCd(value), setMass(kg) that move the corresponding slider and update everything, and
- getState() returning plain numbers in SI units: {speed, angle, cd, mass, drag: {range, maxHeight, flightTime}, noDrag: {range, maxHeight, flightTime}}.

[The lab handout and the teacher’s email were placed in the working directory.]
```

<a id="zh-cn"></a>
## 简体中文

AI 译文，未经人工审校。请对照原文阅读；翻译不等于核实来源，也不授予再利用许可。

```text
物理实验用的空气阻力模拟
```

### 做法

Amazon Ergo 官方发布展示：单文件空气阻力抛体实验模拟。未独立复现。

### 核验状态

已于 2026-12-06（北京）打开 https://www.aboutamazon.com/amazon-ergo。About Amazon 官方发布文，日期 2026 年 12 月 1 日（schema datePublished 2026-12-01T17:45:05.191Z）。未独立复现。

### 模型依据（译文）

```text
Amazon Frontier Model Research (FMR) 对 Amazon Ergo 的官方发布方声明。未独立复现。
```

### 公开提示词（译文）

```text
我教物理，周四课上做空气阻力实验——讲义（lab_handout.md）和我的邮件（email_from_teacher.txt）里有装置和数据。能否做成他们要用的模拟，保存为 projectile.html？需要发射速度、发射角、阻力系数和球质量的滑块，在同一张图上画出有阻力和无阻力的轨迹，并显示两种情况的射程、最大高度和飞行时间。请做成一个自包含文件：不要库、不要从网上加载任何东西、不要往设备存文件，因为它在学校 LMS 的沙箱 iframe 里运行。必须在 Chromebook（1240x760）和手机（390x700）上不用滚动就能放下。

我们的 LMS 会在发布前对每个交互做自动检查，所以页面需要一个小钩子：全局 window.demo，包含
- setSpeed(m_per_s)、setAngle(degrees)、setCd(value)、setMass(kg)，用来移动对应滑块并更新全部内容，以及
- getState()，返回国际单位制的普通数字：{speed, angle, cd, mass, drag: {range, maxHeight, flightTime}, noDrag: {range, maxHeight, flightTime}}。

[实验讲义和教师邮件已放在工作目录。]
```

<a id="zh-tw"></a>
## 繁體中文

AI 譯文，未經人工審校。請對照原文閱讀；翻譯不等於核實來源，也不授予再利用許可。

```text
物理實驗用的空氣阻力模擬
```

### 做法

Amazon Ergo 官方發布展示：單檔空氣阻力拋體實驗模擬。未獨立重現。

### 核驗狀態

已於 2026-12-06（北京）打開 https://www.aboutamazon.com/amazon-ergo。About Amazon 官方發布文，日期 2026 年 12 月 1 日（schema datePublished 2026-12-01T17:45:05.191Z）。未獨立重現。

### 模型依據（譯文）

```text
Amazon Frontier Model Research (FMR) 對 Amazon Ergo 的官方發布方聲明。未獨立重現。
```

### 公開提示詞（譯文）

```text
我教物理，週四課上做空氣阻力實驗——講義（lab_handout.md）和我的郵件（email_from_teacher.txt）裡有裝置和數據。能否做成他們要用的模擬，存成 projectile.html？需要發射速度、發射角、阻力係數和球質量的滑桿，在同一張圖上畫出有阻力和無阻力的軌跡，並顯示兩種情況的射程、最大高度和飛行時間。請做成一個自包含檔案：不要函式庫、不要從網上載入任何東西、不要往裝置存檔，因為它在學校 LMS 的沙箱 iframe 裡執行。必須在 Chromebook（1240x760）和手機（390x700）上不用捲動就能放下。

我們的 LMS 會在發布前對每個互動做自動檢查，所以頁面需要一個小鉤子：全域 window.demo，包含
- setSpeed(m_per_s)、setAngle(degrees)、setCd(value)、setMass(kg)，用來移動對應滑桿並更新全部內容，以及
- getState()，回傳國際單位制的普通數字：{speed, angle, cd, mass, drag: {range, maxHeight, flightTime}, noDrag: {range, maxHeight, flightTime}}。

[實驗講義和教師郵件已放在工作目錄。]
```

<a id="ja"></a>
## 日本語

AI 翻訳であり、人による校閲は未実施です。原文と併せてお読みください。翻訳は出典の検証や再利用の許諾を意味しません。

```text
物理実験のための空気抵抗シミュレーション
```

### 制作方法

Amazon Ergo 公式ローンチのショーケース。空気抵抗つき投射運動の単一ファイル実験シミュレータ。再実行はしていない。

### 検証状況

2026-12-06（北京）に https://www.aboutamazon.com/amazon-ergo を開いた。About Amazon 公式発表。日付は 2026 年 12 月 1 日（schema datePublished 2026-12-01T17:45:05.191Z）。再実行はしていない。

### モデルの根拠（翻訳）

```text
Amazon Frontier Model Research (FMR) による Amazon Ergo の公式発行元の主張。再実行はしていない。
```

### 公開プロンプト（翻訳）

```text
物理を教えていて、木曜日の授業で空気抵抗の実験をします。手順書（lab_handout.md）と私のメール（email_from_teacher.txt）に装置と数値が書いてあります。生徒が使うシミュレーションを projectile.html として作れますか。発射速度、発射角、抗力係数、球の質量のスライダーが必要で、抗力ありとなしの軌跡を同じ図に描き、両方の飛距離・最高点・飛行時間を示すこと。自己完結の 1 ファイルにしてください。ライブラリなし、ネットからの読み込みなし、端末への保存なし。学校の LMS のサンドボックス iframe で動くからです。Chromebook（1240x760）とスマホ（390x700）ではスクロールなしで収まること。

LMS は公開前に自動チェッカーを走らせるので、ページには小さなフックが必要です。グローバルな window.demo に
- 対応するスライダーを動かして全体を更新する setSpeed(m_per_s)、setAngle(degrees)、setCd(value)、setMass(kg)、および
- SI 単位の素の数値を返す getState()：{speed, angle, cd, mass, drag: {range, maxHeight, flightTime}, noDrag: {range, maxHeight, flightTime}}。

[実験の手順書と教師のメールは作業ディレクトリに置かれています。]
```

<a id="ko"></a>
## 한국어

사람의 검수를 거치지 않은 AI 번역입니다. 원문과 함께 읽어 주세요. 번역은 출처 검증이나 재사용 허가를 의미하지 않습니다.

```text
물리 실험용 공기 저항 시뮬레이션
```

### 제작 방법

Amazon Ergo 공식 출시 쇼케이스. 공기 저항 투사체 실험용 단일 파일 시뮬레이션. 독립적으로 재현하지 않음.

### 검증 상태

2026-12-06(베이징)에 https://www.aboutamazon.com/amazon-ergo 를 열었습니다. About Amazon 공식 출시 글이며 날짜는 2026년 12월 1일(schema datePublished 2026-12-01T17:45:05.191Z)입니다. 재현하지 않았습니다.

### 모델 근거 (번역)

```text
Amazon Frontier Model Research (FMR)의 Amazon Ergo 공식 게시자 주장. 독립적으로 재현하지 않음.
```

### 공개 프롬프트 (번역)

```text
물리학을 가르치고, 목요일 수업에서 공기 저항 실험을 합니다. 안내문(lab_handout.md)과 제 이메일(email_from_teacher.txt)에 장치와 수치가 있습니다. 학생들이 쓸 시뮬레이션을 projectile.html 로 만들어 줄 수 있나요? 발사 속도, 발사 각도, 항력 계수, 공 질량 슬라이더가 필요하고, 항력이 있을 때와 없을 때의 궤적을 같은 그림에 그리며, 둘 다의 사거리·최고 높이·비행 시간을 보여 줘야 합니다. 자급식 한 파일로 해 주세요. 라이브러리 없음, 인터넷에서 불러오기 없음, 기기에 저장 없음. 학교 LMS의 샌드박스 iframe에서 돌아가기 때문입니다. Chromebook(1240x760)과 휴대폰(390x700)에서는 스크롤 없이 들어가야 합니다.

LMS가 공개 전에 모든 인터랙티브에 자동 검사기를 돌리므로, 페이지에는 작은 훅이 필요합니다. 전역 window.demo 에
- 해당 슬라이더를 움직이고 전체를 갱신하는 setSpeed(m_per_s), setAngle(degrees), setCd(value), setMass(kg), 그리고
- SI 단위의 일반 숫자를 반환하는 getState(): {speed, angle, cd, mass, drag: {range, maxHeight, flightTime}, noDrag: {range, maxHeight, flightTime}}.

[실험 안내문과 교사 이메일은 작업 디렉터리에 두었습니다.]
```
