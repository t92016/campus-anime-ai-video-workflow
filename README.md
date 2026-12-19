# 校園動漫風 AI 影片工作流

**先寫好腳本，再用這套工作流製片。** 一般 AI Agent 或聊天機器人就能協助寫稿。交給製片 Agent 前，請確認事實、台詞、角色、時長和哪些資料可以公開。

[▶ 在 YouTube 看成片《忠義國小介紹影片》](https://www.youtube.com/watch?v=-8sVbFrDLkM) · [製作復盤與觀看時間點](docs/film06.md) · [給 Agent 的執行指令](AGENTS.md)

本工作流以新北市蘆洲區忠義國小為主要使用情境。校園實景轉成明亮 2D 卡通背景，阿忠、小義、小豆苗用問答介紹校園，搭配真實團隊照片、資訊卡和集卡進度。若要製作真人比例、寫實光影的影片，請改看同作者的[校園寫實風工作流](https://github.com/t92016/campus-realism-ai-video-workflow)。

## 忠義國小續作直接取用 v001

[三位角色的正式資產庫](https://github.com/t92016/zhongyi-anime-character-assets) · [下載固定版本 ZIP](https://github.com/t92016/zhongyi-anime-character-assets/archive/7c41836ef974c0cf8396abc9bdf705bd72bf7d63.zip) · [Agent 讀取步驟](docs/cast.md#v001)

阿忠、小義、小豆苗的定妝圖、四視角、六表情、透明校徽、原創合成聲線與生成稿已另庫公開。指定忠義原版時，先按角色 ID 取用並驗證，省去重新定妝與選音。其他學校使用自己的角色和校園識別。

## 交給任何 Agent 的起始指令

> 請先讀本倉庫 AGENTS.md。我要製作校園動漫風影片，下面是核准腳本與可使用的素材。先盤點角色、場景、聲音、授權和缺件，建立逐鏡時間軸與驗收表。先試作最難的一段，再按約定批次製作。保留繁中原文、固定聲線及可重剪素材。缺少能力時列明替代步驟，不得虛報生成或驗收。沒有授權不要啟動付費資源或發布影片。

**不需要 Muse.ai。** 原片沿用了 Muse.ai 階段的腳本和圖片，任何具備生圖能力的 Agent 都可以從授權參考或自訂設定獨立完成角色圖、場景與關鍵姿勢。要得到有聲動畫，還需要語音、動態生成或動畫製作、剪輯及驗收工具。可以由不同工具或人員分工，不限 Agent 品牌。

## 從哪裡開始

| 你手上的材料 | 下一步 |
|---|---|
| 只有想法 | 用 [腳本表](templates/script.md) 寫好逐鏡台詞，交給委託人確認 |
| 腳本已確認 | 讀 [製片步驟](docs/production.md)，建立私有工作目錄並標記缺件 |
| 要沿用忠義角色或換成其他角色 | 讀 [美術、聲音與提示詞](docs/cast.md)，選擇沿用資產或新設計 |
| 已有首幀與乾音 | 讀 [Colab、Breeze TTS 2、MiniMax H3 實作](docs/runtime.md)，也可使用其他能履行相同輸出要求的工具 |
| 已有分鏡影片 | 讀 [品質規範](docs/quality.md)，填 [逐鏡驗收表](templates/qa.md)，進行時間軸校驗、合成與交付 |
| 接手別的 Agent | 讀 [交接範本](templates/handoff.md) 與 [兩次交接復盤](docs/film06.md)，確認已採用的版本 |

## 不用 GPU 先試跑

Python 3.10 以上。從倉庫根目錄執行。Windows 可將 python 換成 py -3。

```text
python tools/film.py init ../my-campus-film
python tools/film.py plan ../my-campus-film
python -m unittest discover -s tests -v
```

範例會在倉庫外建立工作目錄，產生兩段示例的剪輯表、SRT 和缺件清單。示例用來驗證格式，製片前請換成自己的內容。準備好等長的無聲分鏡與混音，再用 FFmpeg、ffprobe 執行：

```text
python tools/film.py render ../my-campus-film
```

工具不會登入、下載模型、生成聲音、啟動 GPU 或公開影片。詳見[輸入契約與驗收](docs/production.md)。倉庫提供工作流、提示詞、參數、測試與工具；不附學童相片、固定聲線 WAV、原始角色圖、校徽、影片母檔或雲端憑證。忠義原版素材請從上方獨立資產庫讀取。公開範例請看上方 YouTube 連結。
