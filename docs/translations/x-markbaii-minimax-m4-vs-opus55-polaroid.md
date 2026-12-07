# x-markbaii-minimax-m4-vs-opus55-polaroid

Author / 作者 / 作者 / 作者 / 제작자: @MarkBaii（MarkBai｜鲸鱼娘的人类运营）

[Original source / 原帖 / 原帖 / 原投稿 / 원문](https://x.com/MarkBaii/status/2129592259566031028)

[English](#en) · [简体中文](#zh-cn) · [繁體中文](#zh-tw) · [日本語](#ja) · [한국어](#ko)

## Original / 原文

```text
MiniMax M4 vs Opus 5.5 — same-prompt interactive WebGL2 Polaroid
```

### Model evidence / 模型依据

```text
Author claim: MiniMax M4 vs Claude Opus 5.5, same prompt, one-shot single HTML file. Not independently re-run.
```

### Original prompt / 原始提示词

```text
做一个独立的 HTML 文件，用原生 WebGL2 和手写 GLSL ES 3.00 渲染一台可交互的 3D 拍立得相机。

【硬性约束】
- 只有一个 .html 文件，零依赖：不用 Three.js 或任何库，不加载任何外部图片、字体、模型、CDN。
- 所有几何体在 JavaScript 里程序化生成，所有贴图、屏幕内容和照片画面都在着色器里程序化绘制。
- 双击文件即可在最新版 Chrome 里运行，控制台不能有报错，在普通笔记本上保持 60fps。

【物体设计】
- 一台 即时成像相机（拍立得），设计语言参考 Dieter Rams / Teenage Engineering：克制、几何感强、细节精确。品牌和外形都是原创的，不仿任何现有型号。
- 机身是前低后高的楔形盒体，倒角圆角，哑光奶白色塑料外壳，配一处橙色点缀（快门键）。
- 正面有一个多片式镜头：同心圆的镜筒台阶、带镀膜反光的玻璃镜片、对焦刻度环。镜头旁边有一扇半透明的闪光灯窗（里面有菲涅尔纹路），还有取景器窗和一个小小的测光孔。
- 正面底部有一条出片口。顶部有橙色快门键、一个带刻度的金属曝光旋钮（调亮 / 调暗），侧面有电源键和一个能打开的相纸仓门。
- 背面有一小块单色点阵屏，显示剩余张数、曝光档位、闪光灯状态和电量格。
- 机身上有丝印小字标签（虚构品牌名、型号、INSTANT、AUTO FOCUS、116mm f/11 等），用 Canvas 2D 光栅化成一张纹理即可。

【渲染】
- 逐像素 PBR 风格着色：塑料、拉丝金属、镜头玻璃（带镀膜的彩色反光）、半透明闪光灯窗四种材质要有明显区别。
- 程序化生成的摄影棚环境光（柔光箱反射），不使用环境贴图文件。
- 点阵屏内容在片元着色器里用有符号距离场逐像素绘制，带轻微的像素格栅和辉光。
- 照片是白色宽边框的相纸，画面区域在着色器里程序化生成（比如随机种子的日落 / 海边 / 几何风景，每张不同）。
- 地面有柔和的接触阴影，背景是带细网格线的浅色设计稿风格。

【交互】
- 鼠标拖拽旋转机身，滚轮缩放，带惯性和阻尼；松手后缓慢回正到一个好看的默认角度。
- 用射线拾取实现点击：按键点下去有下沉动画，曝光旋钮可以拖动旋转，并有档位吸附。
- 按电源键：镜筒带阻尼弹出，点阵屏亮起，闪光灯开始充电（屏上有充电进度）。
- 按快门：闪光灯窗瞬间爆亮，整个场景被短暂打亮；随后马达把照片从出片口慢慢推出来，剩余张数减一。
- 刚出来的照片画面是深灰蓝色，接下来大约 10 秒慢慢显影：先浮出轮廓，再出现颜色，最后颜色定住。曝光旋钮的档位会影响最终的明暗。
- 照片出片后落到相机前方的地面上，可以点击拾起、拖动；多张照片会散落叠在一起。
- 拍到 0 张时屏幕提示更换相纸，点击仓门带阻尼弹开，再点一下就能装入新相纸。
- 用 Web Audio API 合成：按键的塑料咔哒声、快门的机械声、闪光灯充电时升调的高频啸叫、出片时的马达嗡嗡声。
```

### Source rights / 来源许可

```text
许可未知 · 仅出处链接（不本地再托管）· MIT 只覆盖源码
```

<a id="en"></a>
## English

AI translation, not human-reviewed. Read the original alongside it; translation does not verify the source or grant reuse rights.

```text
MiniMax M4 vs Opus 5.5 — same-prompt interactive WebGL2 Polaroid
```

### Method

Single HTML file · native WebGL2 + handwritten GLSL ES 3.00 · no Three.js or external assets · comparison video

### Verification

Opened https://x.com/MarkBaii/status/2129592259566031028 on 2026-12-07 (Beijing). HTTP 200. Prompt reply opened. Not independently re-run.

### Model evidence (translation)

```text
Author claim: MiniMax M4 vs Claude Opus 5.5, same prompt, one-shot single HTML file. Not independently re-run.
```

### Published prompt (translation)

```text
Make a standalone HTML file that renders an interactive 3D instant camera with native WebGL2 and handwritten GLSL ES 3.00.

[Hard constraints]
- Only one .html file, zero dependencies: no Three.js or any library, and load no external images, fonts, models, or CDNs.
- All geometry is generated procedurally in JavaScript; all textures, screen contents, and photo images are drawn procedurally in shaders.
- Double-clicking the file must run in the latest Chrome with no console errors, and hold 60fps on an ordinary laptop.

[Object design]
- An instant camera (Polaroid-style). Design language references Dieter Rams / Teenage Engineering: restrained, geometric, precise in detail. Brand and shape are original; do not copy any existing model.
- The body is a wedge box, lower in front and higher in back, with rounded chamfers, a matte milky-white plastic shell, and one orange accent (the shutter button).
- The front has a multi-element lens: concentric barrel steps, coated glass with colored reflections, and a focus scale ring. Beside the lens: a translucent flash window (Fresnel ridges inside), a viewfinder window, and a small metering hole.
- A film-ejection slot at the bottom of the front. On top: the orange shutter, a metal exposure dial with tick marks (brighter / darker). On the side: a power button and a film-door that can open.
- On the back: a small monochrome dot-matrix screen showing remaining shots, exposure stop, flash status, and battery bars.
- Tiny printed labels on the body (fictional brand, model, INSTANT, AUTO FOCUS, 116mm f/11, etc.), rasterized to one texture with Canvas 2D.

[Rendering]
- Per-pixel PBR-style shading. Plastic, brushed metal, lens glass (coated colored reflections), and the translucent flash window must read as four distinct materials.
- Procedural studio lighting (soft-box reflections). Do not use an environment-map file.
- Dot-matrix contents are drawn per-pixel in the fragment shader with signed distance fields, plus a slight pixel grid and glow.
- Photos are white wide-border instant prints. The picture area is generated in the shader (seeded sunset / seashore / geometric landscape; each print different).
- Soft contact shadows on the ground. Background is a light design-sheet with a fine grid.

[Interaction]
- Drag to orbit the body, wheel to zoom, with inertia and damping; on release it slowly returns to a good default angle.
- Ray-picked clicks: buttons depress, the exposure dial can be dragged to rotate and snaps to stops.
- Power button: the barrel eases out, the screen lights, the flash starts charging (progress on screen).
- Shutter: the flash window pops bright and the scene is briefly lit; a motor then eases the print out of the slot and remaining shots decrease by one.
- A fresh print starts deep grey-blue and develops over about 10 seconds: outlines first, then color, then it settles. The exposure dial changes final brightness.
- Ejected prints fall to the ground in front of the camera; click to pick up and drag. Multiple prints scatter and stack.
- At 0 shots the screen asks for new film; click the door to ease it open, click again to load a new pack.
- Synthesize with Web Audio API: plastic click of keys, mechanical shutter, rising high-frequency flash charge, motor hum on eject.
```

<a id="zh-cn"></a>
## 简体中文

AI 译文，未经人工审校。请对照原文阅读；翻译不等于核实来源，也不授予再利用许可。

```text
MiniMax M4 vs Opus 5.5 — 同提示词可交互 WebGL2 拍立得
```

### 做法

单文件 HTML · 原生 WebGL2 + 手写 GLSL ES 3.00 · 不用 Three.js 或外部资源 · 对比视频

### 核验状态

已于 2026-12-07（北京）打开 https://x.com/MarkBaii/status/2129592259566031028。HTTP 200。提示词回复已打开。未独立复现。

### 模型依据（译文）

```text
作者声明：MiniMax M4 对 Claude Opus 5.5，同提示词一次生成单文件 HTML。未独立复现。
```

### 公开提示词（译文）

```text
做一个独立的 HTML 文件，用原生 WebGL2 和手写 GLSL ES 3.00 渲染一台可交互的 3D 拍立得相机。

【硬性约束】
- 只有一个 .html 文件，零依赖：不用 Three.js 或任何库，不加载任何外部图片、字体、模型、CDN。
- 所有几何体在 JavaScript 里程序化生成，所有贴图、屏幕内容和照片画面都在着色器里程序化绘制。
- 双击文件即可在最新版 Chrome 里运行，控制台不能有报错，在普通笔记本上保持 60fps。

【物体设计】
- 一台 即时成像相机（拍立得），设计语言参考 Dieter Rams / Teenage Engineering：克制、几何感强、细节精确。品牌和外形都是原创的，不仿任何现有型号。
- 机身是前低后高的楔形盒体，倒角圆角，哑光奶白色塑料外壳，配一处橙色点缀（快门键）。
- 正面有一个多片式镜头：同心圆的镜筒台阶、带镀膜反光的玻璃镜片、对焦刻度环。镜头旁边有一扇半透明的闪光灯窗（里面有菲涅尔纹路），还有取景器窗和一个小小的测光孔。
- 正面底部有一条出片口。顶部有橙色快门键、一个带刻度的金属曝光旋钮（调亮 / 调暗），侧面有电源键和一个能打开的相纸仓门。
- 背面有一小块单色点阵屏，显示剩余张数、曝光档位、闪光灯状态和电量格。
- 机身上有丝印小字标签（虚构品牌名、型号、INSTANT、AUTO FOCUS、116mm f/11 等），用 Canvas 2D 光栅化成一张纹理即可。

【渲染】
- 逐像素 PBR 风格着色：塑料、拉丝金属、镜头玻璃（带镀膜的彩色反光）、半透明闪光灯窗四种材质要有明显区别。
- 程序化生成的摄影棚环境光（柔光箱反射），不使用环境贴图文件。
- 点阵屏内容在片元着色器里用有符号距离场逐像素绘制，带轻微的像素格栅和辉光。
- 照片是白色宽边框的相纸，画面区域在着色器里程序化生成（比如随机种子的日落 / 海边 / 几何风景，每张不同）。
- 地面有柔和的接触阴影，背景是带细网格线的浅色设计稿风格。

【交互】
- 鼠标拖拽旋转机身，滚轮缩放，带惯性和阻尼；松手后缓慢回正到一个好看的默认角度。
- 用射线拾取实现点击：按键点下去有下沉动画，曝光旋钮可以拖动旋转，并有档位吸附。
- 按电源键：镜筒带阻尼弹出，点阵屏亮起，闪光灯开始充电（屏上有充电进度）。
- 按快门：闪光灯窗瞬间爆亮，整个场景被短暂打亮；随后马达把照片从出片口慢慢推出来，剩余张数减一。
- 刚出来的照片画面是深灰蓝色，接下来大约 10 秒慢慢显影：先浮出轮廓，再出现颜色，最后颜色定住。曝光旋钮的档位会影响最终的明暗。
- 照片出片后落到相机前方的地面上，可以点击拾起、拖动；多张照片会散落叠在一起。
- 拍到 0 张时屏幕提示更换相纸，点击仓门带阻尼弹开，再点一下就能装入新相纸。
- 用 Web Audio API 合成：按键的塑料咔哒声、快门的机械声、闪光灯充电时升调的高频啸叫、出片时的马达嗡嗡声。
```

<a id="zh-tw"></a>
## 繁體中文

AI 譯文，未經人工審校。請對照原文閱讀；翻譯不等於核實來源，也不授予再利用許可。

```text
MiniMax M4 vs Opus 5.5 — 同提示詞可互動 WebGL2 拍立得
```

### 做法

單檔 HTML · 原生 WebGL2 + 手寫 GLSL ES 3.00 · 不用 Three.js 或外部資源 · 對比影片

### 核驗狀態

已於 2026-12-07（北京）打開 https://x.com/MarkBaii/status/2129592259566031028。HTTP 200。提示詞回覆已打開。未獨立重現。

### 模型依據（譯文）

```text
作者聲明：MiniMax M4 對 Claude Opus 5.5，同提示詞一次生成單檔 HTML。未獨立重現。
```

### 公開提示詞（譯文）

```text
做一個獨立的 HTML 檔案，用原生 WebGL2 和手寫 GLSL ES 3.00 渲染一台可互動的 3D 拍立得相機。

【硬性約束】
- 只有一個 .html 檔案，零依賴：不用 Three.js 或任何庫，不載入任何外部圖片、字體、模型、CDN。
- 所有幾何體在 JavaScript 裡程序化生成，所有貼圖、螢幕內容和照片畫面都在著色器裡程序化繪製。
- 雙擊檔案即可在最新版 Chrome 裡執行，控制台不能有報錯，在普通筆記本上保持 60fps。

【物體設計】
- 一台 即時成像相機（拍立得），設計語言參考 Dieter Rams / Teenage Engineering：克制、幾何感強、細節精確。品牌和外形都是原創的，不仿任何現有型號。
- 機身是前低後高的楔形盒體，倒角圓角，啞光奶白色塑膠外殼，配一處橙色點綴（快門鍵）。
- 正面有一個多片式鏡頭：同心圓的鏡筒臺階、帶鍍膜反光的玻璃鏡片、對焦刻度環。鏡頭旁邊有一扇半透明的閃光燈窗（裡面有菲涅爾紋路），還有取景器窗和一個小小的測光孔。
- 正面底部有一條出片口。頂部有橙色快門鍵、一個帶刻度的金屬曝光旋鈕（調亮 / 調暗），側面有電源鍵和一個能打開的相紙倉門。
- 背面有一小塊單色點陣屏，顯示剩餘張數、曝光檔位、閃光燈狀態和電量格。
- 機身上有絲印小字標籤（虛構品牌名、型號、INSTANT、AUTO FOCUS、116mm f/11 等），用 Canvas 2D 光柵化成一張紋理即可。

【渲染】
- 逐像素 PBR 風格著色：塑膠、拉絲金屬、鏡頭玻璃（帶鍍膜的彩色反光）、半透明閃光燈窗四種材質要有明顯區別。
- 程序化生成的攝影棚環境光（柔光箱反射），不使用環境貼圖檔案。
- 點陣屏內容在片元著色器裡用有符號距離場逐像素繪製，帶輕微的像素格柵和輝光。
- 照片是白色寬邊框的相紙，畫面區域在著色器裡程序化生成（比如隨機種子的日落 / 海邊 / 幾何風景，每張不同）。
- 地面有柔和的接觸陰影，背景是帶細網格線的淺色設計稿風格。

【互動】
- 滑鼠拖拽旋轉機身，滾輪縮放，帶慣性和阻尼；鬆手後緩慢回正到一個好看的預設角度。
- 用射線拾取實現點擊：按鍵點下去有下沉動畫，曝光旋鈕可以拖動旋轉，並有檔位吸附。
- 按電源鍵：鏡筒帶阻尼彈出，點陣屏亮起，閃光燈開始充電（屏上有充電進度）。
- 按快門：閃光燈窗瞬間爆亮，整個場景被短暫打亮；隨後馬達把照片從出片口慢慢推出來，剩餘張數減一。
- 剛出來的照片畫面是深灰藍色，接下來大約 10 秒慢慢顯影：先浮出輪廓，再出現顏色，最後顏色定住。曝光旋鈕的檔位會影響最終的明暗。
- 照片出片後落到相機前方的地面上，可以點擊拾起、拖動；多張照片會散落疊在一起。
- 拍到 0 張時螢幕提示更換相紙，點擊倉門帶阻尼彈開，再點一下就能裝入新相紙。
- 用 Web Audio API 合成：按鍵的塑膠咔噠聲、快門的機械聲、閃光燈充電時升調的高頻嘯叫、出片時的馬達嗡嗡聲。
```

<a id="ja"></a>
## 日本語

AI 翻訳であり、人による校閲は未実施です。原文と併せてお読みください。翻訳は出典の検証や再利用の許諾を意味しません。

```text
MiniMax M4 vs Opus 5.5 — 同一プロンプトのインタラクティブ WebGL2 インスタントカメラ
```

### 制作方法

単一 HTML · ネイティブ WebGL2 + 手書き GLSL ES 3.00 · Three.js も外部アセットもなし · 比較動画

### 検証状況

2026-12-07（北京）に https://x.com/MarkBaii/status/2129592259566031028 を開いた。HTTP 200。プロンプト返信も開いた。再実行はしていない。

### モデルの根拠（翻訳）

```text
作者の主張：MiniMax M4 対 Claude Opus 5.5。同一プロンプトのワンショット単一 HTML。再実行はしていない。
```

### 公開プロンプト（翻訳）

```text
ネイティブ WebGL2 と手書き GLSL ES 3.00 で、操作できる 3D インスタントカメラを描く独立 HTML ファイルを作る。

【必須制約】
- .html は一つだけ。ゼロ依存：Three.js も他ライブラリも使わず、外部画像・フォント・モデル・CDN も読み込まない。
- すべてのジオメトリは JavaScript で手続き的に生成し、テクスチャ、画面内容、写真もシェーダで手続き的に描く。
- 最新 Chrome でダブルクリック実行でき、コンソールエラーなし。普通のノート PC で 60fps。

【物体】
- インスタントカメラ。デザイン言語は Dieter Rams / Teenage Engineering を参考に、抑制的で幾何的、細部は精密。ブランドと外形はオリジナルで、既存機種を真似しない。
- 本体は前が低く後ろが高い楔形、面取りの丸み、マットな乳白色プラスチック、オレンジのアクセントはシャッターボタンだけ。
- 正面は多枚構成レンズ：同心の鏡筒段、コーティング反射のあるガラス、フォーカス目盛り環。横に半透明のフラッシュ窓（中にフレネル）、ファインダー窓、小さな測光孔。
- 正面下部に排紙口。上面にオレンジのシャッターと目盛り付き金属露出ダイヤル（明るく / 暗く）。側面に電源と開くフィルム扉。
- 背面は小さなモノクロドットマトリクス。残枚数、露出段、フラッシュ状態、電池を表示。
- 本体の小さな印刷ラベル（架空ブランド、型番、INSTANT、AUTO FOCUS、116mm f/11 など）は Canvas 2D で一枚のテクスチャにする。

【描画】
- ピクセル単位の PBR 風シェーディング。プラスチック、ヘアライン金属、レンズガラス（コートの色反射）、半透明フラッシュ窓の四素材ははっきり違うこと。
- 手続き的なスタジオ照明（ソフトボックス反射）。環境マップファイルは使わない。
- ドットマトリクスはフラグメントシェーダで符号付き距離場をピクセル描画し、薄い画素グリッドとグローを付ける。
- 写真は白い広い枠の印画。画面はシェーダで生成（乱数シードの夕日 / 海岸 / 幾何風景、毎回違う）。
- 地面に柔らかい接触影。背景は細いグリッドの薄いデザインシート。

【操作】
- ドラッグで本体を回し、ホイールでズーム。慣性と減衰あり。離すと良い既定角度へゆっくり戻る。
- レイピックのクリック：ボタンは沈み、露出ダイヤルはドラッグ回転して段にスナップ。
- 電源：鏡筒が減衰つきで飛び出し、画面が点灯し、フラッシュ充電開始（画面に進捗）。
- シャッター：フラッシュ窓が一瞬光りシーンが短く照らされ、モーターが印画を排紙口から押し出し残枚数が一つ減る。
- 出た直後は深い灰青で、約 10 秒かけて現像：輪郭、色、定着。露出ダイヤルが最終の明暗を変える。
- 排出された印画はカメラ前の地面へ落ち、クリックで拾ってドラッグ。複数枚は散らばって重なる。
- 0 枚で画面がフィルム交換を案内。扉をクリックして減衰つきで開き、もう一度で新品を入れる。
- Web Audio API で合成：ボタンのプラスチック音、機械シャッター、充電の上昇する高周波、排出モーター。
```

<a id="ko"></a>
## 한국어

사람의 검수를 거치지 않은 AI 번역입니다. 원문과 함께 읽어 주세요. 번역은 출처 검증이나 재사용 허가를 의미하지 않습니다.

```text
MiniMax M4 vs Opus 5.5 — 동일 프롬프트 인터랙티브 WebGL2 폴라로이드
```

### 제작 방법

단일 HTML · 네이티브 WebGL2 + 손글씨 GLSL ES 3.00 · Three.js나 외부 에셋 없음 · 비교 영상

### 검증 상태

2026-12-07(베이징)에 https://x.com/MarkBaii/status/2129592259566031028 를 열었습니다. HTTP 200. 프롬프트 답글도 열었습니다. 재현하지 않았습니다.

### 모델 근거 (번역)

```text
작성자 주장: MiniMax M4 대 Claude Opus 5.5, 동일 프롬프트 원샷 단일 HTML. 독립적으로 재현하지 않음.
```

### 공개 프롬프트 (번역)

```text
네이티브 WebGL2와 손글씨 GLSL ES 3.00으로 조작 가능한 3D 즉석 카메라를 그리는 독립 HTML 파일을 만드세요.

【필수 제약】
- .html 파일 하나뿐, 의존성 없음: Three.js나 다른 라이브러리 없이 외부 이미지·글꼴·모델·CDN도 불러오지 마세요.
- 모든 지오메트리는 JavaScript에서 절차적으로 만들고, 텍스처·화면 내용·사진도 셰이더에서 절차적으로 그리세요.
- 최신 Chrome에서 더블클릭으로 실행되고 콘솔 오류가 없어야 하며, 일반 노트북에서 60fps를 유지하세요.

【물체 설계】
- 즉석 카메라(폴라로이드 스타일). 디자인 언어는 Dieter Rams / Teenage Engineering을 참고해 절제되고 기하적이며 세부까지 정확해야 합니다. 브랜드와 외형은 오리지널이며 기존 기종을 흉내 내지 마세요.
- 본체는 앞이 낮고 뒤가 높은 쐐기형 상자, 모서리 라운드, 무광 유백색 플라스틱, 주황 포인트는 셔터 버튼 하나.
- 전면은 다매 렌즈: 동심 경통 단, 코팅 반사가 있는 유리, 초점 눈금 링. 옆에 반투명 플래시 창(안에 프레넬), 뷰파인더 창, 작은 측광 구멍.
- 전면 하단에 배출구. 위쪽에 주황 셔터와 눈금 있는 금속 노출 다이얼(밝게 / 어둡게). 옆면에 전원과 열리는 필름 문.
- 뒷면은 작은 단색 도트 매트릭스 화면으로 남은 장수, 노출 단, 플래시 상태, 배터리 칸을 표시.
- 본체의 작은 인쇄 라벨(가상 브랜드, 모델, INSTANT, AUTO FOCUS, 116mm f/11 등)은 Canvas 2D로 텍스처 한 장.

【렌더링】
- 픽셀 단위 PBR 풍 셰이딩. 플라스틱, 헤어라인 금속, 렌즈 유리(코팅 색 반사), 반투명 플래시 창 네 재질이 분명히 달라야 합니다.
- 절차적 스튜디오 조명(소프트박스 반사). 환경 맵 파일은 쓰지 마세요.
- 도트 매트릭스는 프래그먼트 셰이더에서 부호 있는 거리 장으로 픽셀 그리고, 약한 화소 격자와 글로우를 넣으세요.
- 사진은 흰 넓은 테두리 인화지. 화면은 셰이더에서 생성(시드 있는 노을 / 해변 / 기하 풍경, 장마다 다름).
- 바닥에 부드러운 접촉 그림자. 배경은 가는 격자 있는 밝은 디자인 시트.

【상호작용】
- 드래그로 본체를 돌리고 휠로 줌, 관성과 감쇠. 손을 떼면 보기 좋은 기본 각도로 천천히 돌아옴.
- 레이 피킹 클릭: 버튼은 눌리고, 노출 다이얼은 드래그로 회전하며 단에 스냅.
- 전원: 경통이 감쇠와 함께 나오고 화면이 켜지며 플래시 충전 시작(화면에 진행).
- 셔터: 플래시 창이 순간 밝아지고 장면이 짧게 밝혀진 뒤, 모터가 사진을 배출구에서 밀어 내고 남은 장수가 하나 줄어듦.
- 막 나온 사진은 짙은 회청색이며 약 10초 동안 현상: 윤곽, 색, 정착. 노출 다이얼이 최종 명암을 바꿈.
- 배출된 사진은 카메라 앞 바닥에 떨어지고 클릭해 집어 드래그. 여러 장은 흩어져 겹침.
- 0장이 되면 화면이 필름 교체를 안내. 문을 클릭해 감쇠와 함께 열고, 다시 클릭하면 새 팩을 넣음.
- Web Audio API로 합성: 버튼의 플라스틱 클릭, 기계 셔터, 충전 시 올라가는 고주파, 배출 모터 웅웅.
```
