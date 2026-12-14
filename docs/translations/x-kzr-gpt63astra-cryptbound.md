# x-kzr-gpt63astra-cryptbound

Author / 作者 / 作者 / 作者 / 제작자: @_kzr（Keijiro Takahashi）

[Original source / 原帖 / 原帖 / 原投稿 / 원문](https://x.com/_kzr/status/2132026125111230725)

[English](#en) · [简体中文](#zh-cn) · [繁體中文](#zh-tw) · [日本語](#ja) · [한국어](#ko)

## Original / 原文

```text
Cryptbound — Unity dungeon crawler from a published Codex prompt
```

### Model evidence / 模型依据

```text
Author claim: same prompt as an earlier test, GPT-6.3 Astra persistent; Unity CLI Generator for assets. Session 2h 9m 2s. Not independently re-run.
```

### Original prompt / 原始提示词

```text
ダンジョンクロール型ローグライトゲームを作成してください。題名は "Cryptbound" とします。

コンセプトアートを concept1.png, concept2.png に用意しました。ゲームデザインやアートアセット生成の参考にしてください。

このゲームは基本的に一本道で進行します。一本道で敵の出てくる方向も決まっているため、操作が簡単で済む、というものを狙っています。

操作はカーソルキーで前後左右に平行移動し、X で攻撃、Z で防御します。攻撃や防御の方向は自動的に補正されます。

防御にはスタミナを消費するため、防御しっぱなしでずっと耐えるということはできません。あくまでも一時的に耐え凌ぐために使用できるものとなっています。

防御はパリィとしての機能もあります。敵は攻撃する際に分かりやすい予備動作があり、攻撃の瞬間に合わせて防御ボタンを押すことでパリィが成立します。パリィが成立すると、カメラが専用の演出カメラになり、攻撃ボタンを押すように促す表示が現れます。ここで攻撃ボタンを押すとカウンター攻撃成立となり、大ダメージを与え、スタミナを回復できます。この一連のシーケンスはシネマティックで派手な演出にして盛り上がるようにしてください。

経験値を貯めることによりレベルアップができます。基本的な性能が向上するほか、スキルを選択して習得することができます。ここでは、例えば移動速度が向上したり、コンボ攻撃ができるようになったり、というようなものです。

ダンジョンは一本道ですが、区切りの感覚を与えるために、一定の間隔で階層が切り替わります。各階層の最後にはガーディアン（ゴーレム）がいて、通常よりも熾烈な攻撃を仕掛けてきます。これを倒すことで階層クリアとなり、次の階層がまた始まります。このガーディアン登場から打倒、階層クリア、次階層突入、の流れには適切な演出を付けて雰囲気を盛り上げるようにしてください。

コンセプトアートにあるプレイヤ、スケルトン、ゴーレムのキャラクターのデザインは、「上半身のみ、両手パーツは胴体から分離」というルールを適用しています。これはボーンアニメーションを使わずに各パーツの位置・回転だけで動きを表現できるようにするための工夫です。動きをつける際にはこれを活用してください。

スケルトンとゴーレムは直接攻撃を想定していますが、ゴーストは魔法による遠隔攻撃を想定しています。そのため、ゴーストは上記のようなパーツ分けを行っていません。

ゲーム内のテキストはすべて英語にしてください。

ゲームの内容は、約20分ぐらい遊べるものを目指しています。スキルの種類の数や、戦闘のバリエーションの作り方、ゲーム進行などについて、大体その程度のボリューム感を作り出せるようにしてください。20分以降は、際限無く難易度が増していって、どこかでプレイヤーは倒される、という想定にしてください。

3Dグラフィックスを駆使した内容にして下さい。画面のオブジェクト密度やエフェクトの派手さも凝ったものにして、いわゆる AAA レベルの品質を目指して下さい。ライティングやポストプロセッシングも駆使して出来る限り高品質なルックを構築して下さい。

ここで目指しているのは簡易的なプロトタイプではなく、あくまでも完成品です。完成品としてのゲーム体験と優れた品質を達成できるまで作業を繰り返して下さい。

なお、ゲームに必要なアセットの生成に unity-ai スキルをできるだけ活用してください。課金先としては keijiro を使用してください。ポイントには上限を設けません。必要な分を消費してください。また、生成にあたってユーザーに確認を求める必要はありません。生成や配置を全自動で進めてください。
```

### Source rights / 来源许可

```text
许可未知 · 提示词与工程在作者 GitHub · 成片仅出处链接 · MIT 只覆盖本仓源码
```

<a id="en"></a>
## English

AI translation, not human-reviewed. Read the original alongside it; translation does not verify the source or grant reuse rights.

```text
Cryptbound — Unity dungeon crawler from a published Codex prompt
```

### Method

Unity 6000.7 dungeon crawler · Codex + unity-ai assets · prompt and project at https://github.com/keijiro/astra-cryptbound · recorded video

### Verification

Opened https://x.com/_kzr/status/2132026125111230725 on 2026-12-14 (UTC). HTTP 200. GitHub https://github.com/keijiro/astra-cryptbound HTTP 200. Japanese game-brief prompt copied from Docs/Prompts.md (wrap-up prompt remains on that page). Media GET 200. Not independently re-run.

### Model evidence (translation)

```text
Author claim: same prompt as an earlier test, GPT-6.3 Astra persistent; Unity CLI Generator for assets. Session 2h 9m 2s. Not independently re-run.
```

### Published prompt (translation)

```text
Please create a dungeon-crawling roguelite called "Cryptbound".

I've prepared concept art in concept1.png and concept2.png. Please use it as a reference for the game design and for generating art assets.

The game follows a single path. The idea is to keep the controls simple by giving the player just one route and having enemies approach from a predictable direction.

Use the arrow keys to move forward, backward, left and right, X to attack and Z to guard. Automatically adjust the direction of attacks and blocks.

Guarding consumes stamina, so the player can't hold down the guard button indefinitely. It's a way to weather an attack for a short time.

Guarding also doubles as a parry. Give enemies a clear windup before each attack. Pressing the guard button just as the attack lands should trigger a parry. On a successful parry, cut to a dedicated cinematic camera and display a prompt to press the attack button. Pressing it at that moment should deliver a counterattack that deals heavy damage and restores stamina. Make the whole sequence feel spectacular and cinematic.

Players can level up by earning experience points. In addition to improving their base stats, they can choose skills to learn, such as faster movement or the ability to chain attacks into combos.

Although the dungeon follows a single path, divide it into floors at regular intervals to give the player a sense of progress. At the end of each floor, a guardian (a golem) attacks much more fiercely than ordinary enemies. Defeating it clears the floor and takes the player to the next one. Build excitement through the staging of the guardian's entrance, its defeat, the floor clear and the transition to the next floor.

The player, skeleton and golem designs in the concept art all follow the same rule. They have only an upper body, with both hands separate from the torso. This lets you animate them simply by moving and rotating each part, without skeletal animation. Please take advantage of this when animating them.

Skeletons and golems are designed for melee attacks, while ghosts cast spells from a distance. That's why the ghosts aren't split into parts like the other characters.

Use English for all in-game text.

I'm aiming for about 20 minutes of gameplay. Plan the number of skills, the variety of encounters and the pace of progression to give the player roughly that much content. After 20 minutes, the difficulty should keep rising without limit until the player eventually falls.

Make full use of 3D graphics. Aim for AAA quality, with densely populated scenes and spectacular effects. Use lighting and post-processing to achieve the highest visual quality you can.

The goal is a finished game. Keep iterating beyond the prototype stage until the game delivers a complete, high-quality experience.

Make as much use as possible of the unity-ai skill to generate the assets the game needs. Bill the usage to keijiro. There's no spending cap on points, so use as many as you need. You don't need to ask me for confirmation before generating assets. Automate both generation and placement.
```

<a id="zh-cn"></a>
## 简体中文

AI 译文，未经人工审校。请对照原文阅读；翻译不等于核实来源，也不授予再利用许可。

```text
Cryptbound — 已公开 Codex 提示词的 Unity 地牢爬行游戏
```

### 做法

Unity 6000.7 地牢爬行 · Codex + unity-ai 素材 · 提示词与工程 https://github.com/keijiro/astra-cryptbound · 录屏视频

### 核验状态

已于 2026-12-14（UTC）打开 https://x.com/_kzr/status/2132026125111230725。HTTP 200。GitHub https://github.com/keijiro/astra-cryptbound HTTP 200。日文游戏简报提示词抄自 Docs/Prompts.md（收尾提示词仍在该页）。媒体 GET 200。未独立复现。

### 模型依据（译文）

```text
作者声明：与先前测试相同的提示词，GPT-6.3 Astra persistent；资源由 Unity CLI Generator 生成。会话 2 小时 9 分 2 秒。未独立复现。
```

### 公开提示词（译文）

```text
请制作一款地牢爬行类 roguelite，标题为 Cryptbound。

我准备了 concept1.png 和 concept2.png 两张概念图，请作为游戏设计和美术资源生成的参考。

游戏基本沿一条路前进。路线和敌人来向都固定，目的是让操作尽量简单。

用方向键前后左右平移，X 攻击，Z 防御。攻击和防御方向自动校正。

防御消耗体力，不能一直按住硬抗，只适合短暂撑过攻击。

防御兼作弹反。敌人攻击前要有清晰预备动作，在命中瞬间按下防御即弹反成功。成功后切到专用演出镜头，并提示按下攻击键；此时按下即反击，造成高伤害并恢复体力。整段要做得电影感、热闹。

攒经验可以升级。除基础属性提升外，还可选择技能，例如移速提高或连击。

地牢虽是一条路，但要按间隔分成楼层。每层末尾有守护者（石像鬼），攻击比普通敌人猛烈。打倒后本层通关并进入下一层。守护者登场、打倒、通关、进入下一层都要有合适演出。

概念图里的玩家、骷髅、石像鬼采用「只有上半身、双手与躯干分离」的规则，以便不用骨骼动画、只靠各部件位移旋转做动作。请利用这一点。

骷髅和石像鬼是近战，幽灵是魔法远程，所以幽灵不做上述部件拆分。

游戏内文字全部用英语。

目标约 20 分钟可玩内容。技能数量、战斗变化和推进节奏按这个体量来。20 分钟之后难度无限上升，直到玩家倒下。

充分使用 3D 图形，物体密度和特效要华丽，目标 AAA 观感。用光照和后期尽量把画面做高。

目标不是简易原型，而是成品。请迭代到能给出完整、高质量的游戏体验。

尽量用 unity-ai 技能生成所需资源。计费账户用 keijiro。点数不设上限，需要多少用多少。生成前不必向用户确认。生成和放置全自动。
```

<a id="zh-tw"></a>
## 繁體中文

AI 譯文，未經人工審校。請對照原文閱讀；翻譯不等於核實來源，也不授予再利用許可。

```text
Cryptbound — 已公開 Codex 提示詞的 Unity 地牢爬行遊戲
```

### 做法

Unity 6000.7 地牢爬行 · Codex + unity-ai 素材 · 提示詞與工程 https://github.com/keijiro/astra-cryptbound · 錄影

### 核驗狀態

已於 2026-12-14（UTC）打開 https://x.com/_kzr/status/2132026125111230725。HTTP 200。GitHub https://github.com/keijiro/astra-cryptbound HTTP 200。日文遊戲簡報提示詞抄自 Docs/Prompts.md（收尾提示詞仍在該頁）。媒體 GET 200。未獨立復現。

### 模型依據（譯文）

```text
作者聲明：與先前測試相同的提示詞，GPT-6.3 Astra persistent；資源由 Unity CLI Generator 生成。會話 2 小時 9 分 2 秒。未獨立復現。
```

### 公開提示詞（譯文）

```text
請製作一款地牢爬行類 roguelite，標題為 Cryptbound。

我準備了 concept1.png 和 concept2.png 兩張概念圖，請作為遊戲設計和美術資源生成的參考。

遊戲基本沿一條路前進。路線和敵人來向都固定，目的是讓操作盡量簡單。

用方向鍵前後左右平移，X 攻擊，Z 防禦。攻擊和防禦方向自動校正。

防禦消耗體力，不能一直按住硬抗，只適合短暫撐過攻擊。

防禦兼作彈反。敵人攻擊前要有清晰預備動作，在命中瞬間按下防禦即彈反成功。成功後切到專用演出鏡頭，並提示按下攻擊鍵；此時按下即反擊，造成高傷害並恢復體力。整段要做得電影感、熱鬧。

攢經驗可以升級。除基礎屬性提升外，還可選擇技能，例如移速提高或連擊。

地牢雖是一條路，但要按間隔分成樓層。每層末尾有守護者（石像鬼），攻擊比普通敵人猛烈。打倒後本層通關並進入下一層。守護者登場、打倒、通關、進入下一層都要有合適演出。

概念圖裡的玩家、骷髏、石像鬼採用「只有上半身、雙手與軀幹分離」的規則，以便不用骨骼動畫、只靠各部件位移旋轉做動作。請利用這一點。

骷髏和石像鬼是近戰，幽靈是魔法遠程，所以幽靈不做上述部件拆分。

遊戲內文字全部用英語。

目標約 20 分鐘可玩內容。技能數量、戰鬥變化和推進節奏按這個體量來。20 分鐘之後難度無限上升，直到玩家倒下。

充分使用 3D 圖形，物體密度和特效要華麗，目標 AAA 觀感。用光照和後期盡量把畫面做高。

目標不是簡易原型，而是成品。請迭代到能給出完整、高品質的遊戲體驗。

盡量用 unity-ai 技能生成所需資源。計費帳戶用 keijiro。點數不設上限，需要多少用多少。生成前不必向使用者確認。生成和放置全自動。
```

<a id="ja"></a>
## 日本語

AI 翻訳であり、人による校閲は未実施です。原文と併せてお読みください。翻訳は出典の検証や再利用の許諾を意味しません。

```text
Cryptbound — 公開プロンプトから作った Unity ダンジョンクローラー
```

### 制作方法

Unity 6000.7 ダンジョンクローラー · Codex + unity-ai · プロンプトとプロジェクト https://github.com/keijiro/astra-cryptbound · 録画

### 検証状況

2026-12-14（UTC）に https://x.com/_kzr/status/2132026125111230725 を開いた。HTTP 200。GitHub https://github.com/keijiro/astra-cryptbound は HTTP 200。日本語のゲーム概要プロンプトは Docs/Prompts.md から収録（締めのプロンプトはそのページに残す）。メディア GET 200。独自再現はしていない。

### モデルの根拠（翻訳）

```text
作者の主張: 以前と同じプロンプトで GPT-6.3 Astra persistent。アセット生成は Unity CLI Generator。セッション 2時間9分2秒。独自再現はしていない。
```

### 公開プロンプト（翻訳）

```text
ダンジョンクロール型ローグライトゲームを作成してください。題名は "Cryptbound" とします。

コンセプトアートを concept1.png, concept2.png に用意しました。ゲームデザインやアートアセット生成の参考にしてください。

このゲームは基本的に一本道で進行します。一本道で敵の出てくる方向も決まっているため、操作が簡単で済む、というものを狙っています。

操作はカーソルキーで前後左右に平行移動し、X で攻撃、Z で防御します。攻撃や防御の方向は自動的に補正されます。

防御にはスタミナを消費するため、防御しっぱなしでずっと耐えるということはできません。あくまでも一時的に耐え凌ぐために使用できるものとなっています。

防御はパリィとしての機能もあります。敵は攻撃する際に分かりやすい予備動作があり、攻撃の瞬間に合わせて防御ボタンを押すことでパリィが成立します。パリィが成立すると、カメラが専用の演出カメラになり、攻撃ボタンを押すように促す表示が現れます。ここで攻撃ボタンを押すとカウンター攻撃成立となり、大ダメージを与え、スタミナを回復できます。この一連のシーケンスはシネマティックで派手な演出にして盛り上がるようにしてください。

経験値を貯めることによりレベルアップができます。基本的な性能が向上するほか、スキルを選択して習得することができます。ここでは、例えば移動速度が向上したり、コンボ攻撃ができるようになったり、というようなものです。

ダンジョンは一本道ですが、区切りの感覚を与えるために、一定の間隔で階層が切り替わります。各階層の最後にはガーディアン（ゴーレム）がいて、通常よりも熾烈な攻撃を仕掛けてきます。これを倒すことで階層クリアとなり、次の階層がまた始まります。このガーディアン登場から打倒、階層クリア、次階層突入、の流れには適切な演出を付けて雰囲気を盛り上げるようにしてください。

コンセプトアートにあるプレイヤ、スケルトン、ゴーレムのキャラクターのデザインは、「上半身のみ、両手パーツは胴体から分離」というルールを適用しています。これはボーンアニメーションを使わずに各パーツの位置・回転だけで動きを表現できるようにするための工夫です。動きをつける際にはこれを活用してください。

スケルトンとゴーレムは直接攻撃を想定していますが、ゴーストは魔法による遠隔攻撃を想定しています。そのため、ゴーストは上記のようなパーツ分けを行っていません。

ゲーム内のテキストはすべて英語にしてください。

ゲームの内容は、約20分ぐらい遊べるものを目指しています。スキルの種類の数や、戦闘のバリエーションの作り方、ゲーム進行などについて、大体その程度のボリューム感を作り出せるようにしてください。20分以降は、際限無く難易度が増していって、どこかでプレイヤーは倒される、という想定にしてください。

3Dグラフィックスを駆使した内容にして下さい。画面のオブジェクト密度やエフェクトの派手さも凝ったものにして、いわゆる AAA レベルの品質を目指して下さい。ライティングやポストプロセッシングも駆使して出来る限り高品質なルックを構築して下さい。

ここで目指しているのは簡易的なプロトタイプではなく、あくまでも完成品です。完成品としてのゲーム体験と優れた品質を達成できるまで作業を繰り返して下さい。

なお、ゲームに必要なアセットの生成に unity-ai スキルをできるだけ活用してください。課金先としては keijiro を使用してください。ポイントには上限を設けません。必要な分を消費してください。また、生成にあたってユーザーに確認を求める必要はありません。生成や配置を全自動で進めてください。
```

<a id="ko"></a>
## 한국어

사람의 검수를 거치지 않은 AI 번역입니다. 원문과 함께 읽어 주세요. 번역은 출처 검증이나 재사용 허가를 의미하지 않습니다.

```text
Cryptbound — 공개된 Codex 프롬프트로 만든 Unity 던전 크롤러
```

### 제작 방법

Unity 6000.7 던전 크롤러 · Codex + unity-ai 에셋 · 프롬프트와 프로젝트 https://github.com/keijiro/astra-cryptbound · 녹화 영상

### 검증 상태

2026-12-14(UTC)에 https://x.com/_kzr/status/2132026125111230725 를 열었다. HTTP 200. GitHub https://github.com/keijiro/astra-cryptbound HTTP 200. 일본어 게임 개요 프롬프트는 Docs/Prompts.md에서 수록(마무리 프롬프트는 해당 페이지에 남김). 미디어 GET 200. 독립 재현하지 않음.

### 모델 근거 (번역)

```text
작성자 주장: 이전 테스트와 같은 프롬프트로 GPT-6.3 Astra persistent. 에셋은 Unity CLI Generator가 생성. 세션 2시간 9분 2초. 독립 재현하지 않음.
```

### 공개 프롬프트 (번역)

```text
던전 크롤 로그라이트 게임을 만들어 주세요. 제목은 Cryptbound 입니다.

concept1.png, concept2.png 컨셉 아트를 준비했습니다. 게임 디자인과 아트 에셋 생성 참고로 사용해 주세요.

게임은 기본적으로 한 줄로 진행됩니다. 길과 적 접근 방향이 정해져 조작을 단순하게 하려는 의도입니다.

방향키로 전후좌우 평행 이동, X로 공격, Z로 방어합니다. 공격·방어 방향은 자동 보정합니다.

방어는 스테미나를 소모하므로 계속 눌러 버틸 수 없고, 잠시 막아 내는 용도입니다.

방어는 패리이기도 합니다. 적 공격 전 예비 동작을 분명하게 하고, 적중 순간에 방어를 누르면 패리가 성공합니다. 성공하면 전용 연출 카메라로 바뀌고 공격 버튼 입력을 유도합니다. 이때 누르면 카운터가 성립해 큰 피해와 스테미나 회복이 됩니다. 이 시퀀스는 시네마틱하고 화려하게 해 주세요.

경험치를 모아 레벨업합니다. 기본 성능 향상 외에 이동 속도 증가, 콤보 공격 같은 스킬을 고를 수 있습니다.

던전은 한 줄이지만 일정 간격으로 층을 나눕니다. 각 층 끝에 가디언(골렘)이 일반 적보다 격렬히 공격합니다. 쓰러뜨리면 층 클리어 후 다음 층이 시작됩니다. 가디언 등장부터 처치, 클리어, 다음 층 진입까지 연출을 넣어 주세요.

컨셉의 플레이어, 스켈레톤, 골렘은 「상체만, 양손은 몸통과 분리」 규칙을 따릅니다. 본 애니메이션 없이 각 파츠의 위치·회전만으로 움직이게 하려는 장치이니 활용해 주세요.

스켈레톤과 골렘은 근접, 고스트는 마법 원거리이므로 고스트는 위 파츠 분할을 하지 않습니다.

게임 텍스트는 모두 영어로 해 주세요.

약 20분 분량을 목표로 스킬 수, 전투 변화, 진행을 잡아 주세요. 20분 이후에는 난이도가 한없이 올라 어딘가에서 플레이어가 쓰러지는 구성입니다.

3D 그래픽을 충분히 쓰고 오브젝트 밀도와 이펙트를 화려하게, AAA 품질을 목표로 해 주세요. 라이팅과 포스트프로세스도 써서 룩을 최대한 높여 주세요.

간단한 프로토타입이 아니라 완성품입니다. 완성된 게임 경험과 높은 품질이 나올 때까지 반복해 주세요.

필요한 에셋 생성에는 unity-ai 스킬을 최대한 쓰세요. 과금은 keijiro 로 하세요. 포인트 상한은 없습니다. 생성 전 사용자 확인은 필요 없습니다. 생성과 배치는 전자동으로 진행하세요.
```
