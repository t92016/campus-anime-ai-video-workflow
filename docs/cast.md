# 角色圖與固定聲線

## 選擇工作模式

## v001

忠義原版續作先取得[核准資產庫](https://github.com/t92016/zhongyi-anime-character-assets)。從工作流根目錄執行以下指令，將素材放在同層的獨立目錄。已存在時先核對版本與本機修改，勿覆蓋既有工作。

```text
git clone https://github.com/t92016/zhongyi-anime-character-assets.git ../zhongyi-assets
git -C ../zhongyi-assets checkout --detach 7c41836ef974c0cf8396abc9bdf705bd72bf7d63
python ../zhongyi-assets/verify.py
```

沒有 Git 時下載[相同版本 ZIP](https://github.com/t92016/zhongyi-anime-character-assets/archive/7c41836ef974c0cf8396abc9bdf705bd72bf7d63.zip)，解壓後在含 manifest.json 的目錄執行 python verify.py。只可讀取網頁的 Agent 可讀[索引](https://raw.githubusercontent.com/t92016/zhongyi-anime-character-assets/7c41836ef974c0cf8396abc9bdf705bd72bf7d63/manifest.json)，以同一網址目錄接上每項 path 下載原始檔，由可驗證檔案的工具核對 SHA-256。未核對時標為待驗。

1. 讀資產庫 AGENTS.md 與 manifest.json。依 characters 下的 AZHONG、XIAOYI、XIAODOUMIAO 取同一 ID 的所有檔案。記錄提交、版本、source_candidate、檔案與雜湊到 qa.md。缺件先重取同版，不自行換聲。
2. portrait.path 供生圖參考。頂層 badge.path 限阿忠、小義的角色左胸。小豆苗保留黃色豆芽。四視角與六表情均已核准為 v001。已下載舊版的工作區可另解壓新版到新目錄，確認 verify.py 報告每人 4 個視角、6 個表情及 2 張總表。
   - 依角色朝向選 views 下的 front、three_quarter、profile 或 back，分別對應正面、四分之三側面、側面、背面。避免鏡像翻轉校徽。
   - 依情緒選 expressions 下的 neutral、happy、surprised、thoughtful、serious 或 sad，分別對應平靜、開心、驚訝、思考、認真、難過。
   - 例如小義側身驚訝時，用 characters.XIAOYI.views.profile.path 鎖定側面輪廓，參考 expressions.surprised.path 的眉眼反應。不要直接覆蓋正面五官。嘴型按發聲調整，背面不露臉。sheets 只供對照。
3. raw.path 是 24 kHz 樣音，搭配 reference_text.path 的原始生成稿。先聽核，差異另存校對稿。依 [TTS 步驟](runtime.md) 把樣音給 --ref-audio、校對後的文字內容給 --ref-text、新台詞給 --text。h3.path 是 48 kHz 單聲道樣音。鎖音影片改用新台詞的排程乾音。
4. 驗證工具核對檔案與聲音格式。新句仍須聽驗，角色動作與嘴型仍依逐鏡表驗收。授權及付費資源另行確認。

## 新設計與原版規格

**其他校園或新角色**：保留導覽、提問、反應三種戲劇功能，按故事調整人數、配色、名稱、表演和徽章規則。建立自己的角色卡，不要沿用忠義校徽。可自行選擇生圖工具，不需要 Muse.ai、指定的聊天平台或特定角色。

## 忠義國小案例的角色卡

| 固定 ID | 視覺辨識與角色功能 | 聲線與歷史設計參數 |
|---|---|---|
| AZHONG 阿忠 | 導覽、運動示範。圓臉、短黑髮、頭頂小髮束、暖棕瀏海 | AZHONG_c002_B，seed 4102。沉穩的高年級學童，略帶男孩感，中音溫暖、咬字清楚 |
| XIAOYI 小義 | 提問、藝術。齊瀏海黑色短鮑伯、髮尾微翹、粉紅髮箍與蝴蝶結 | XIAOYI_c002_A，seed 4111。自然台灣國語，高年級女孩，音色圓潤、柔和自信，避免尖細 |
| XIAODOUMIAO 小豆苗 | 驚喜反應、童軍、邀請。綠豆形頭套、雙葉芽、粉白熊臉、圓耳、桃紅衣黃袖、黃色豆芽圖案、藍短褲 | XIAODOUMIAO_c001_A，seed 3121。中性學童，溫暖、俏皮，避免幼兒腔、電子音和變調 |

阿忠、小義共用黃衣、藍袖與側片、藍短褲、黑鞋，各自左胸一枚原校徽。小豆苗只保留黃色豆芽。三者的臉型、身高差、髮束、眼睛、腮紅、鞋型和手指畫法要跨鏡一致。

## 圖像從哪裡來

原型來自委託人提供的校園四格圖。最早已在前一部片建立三人的角色資產。內建 image_gen 生成定妝草稿，記錄未公開精確模型版本或 seed。借用三師爸教學的灰底資產呈現方式，不沿用真人外貌。本機 Pillow 去除原校徽白底，保留內部高光、顏色與文字，合成在左胸。半身候選 c003 核准後另存 v001，再製四視角及六表情 c001，修正小義表情切格後一併定案為 v001。影片06接續 Muse.ai 製作的角色擴充圖、腳本、場景等，後續又以 ImageGen 重畫體育及舞蹈分解姿勢。這些步驟都可用其他能接受參考圖的生圖工具完成。

### 可直接改寫的生圖提示

> 以核准的〔角色 ID＋參考圖〕為身份基準。繁體中文校園宣導用的明亮 2D 動漫，圓潤大頭、深色清晰輪廓、簡潔賽璐珞色塊、少量柔和陰影。保留〔辨識點與服裝〕。單一人物，中性灰底，完整頭頂到鞋底，雙臂與身體留縫，五官可辨。服裝預留左胸，先不畫字或學校標誌。不要改變年齡、比例、左右配件或鞋型。吉祥物沿用自己的胸前圖案。

1. 定妝後以同一張核准圖生正、左右側、背面，另做常用三分之四角及六表情。用同一尺度排成圖板，檢查鏡像、髮飾、衣袖和腳底。另存帶徽預覽及無徽動畫底片。
2. 每項動作另附「起勢／接觸／隨動／回穩」完整姿勢和手部特寫。生成提示補上持物手、握點、支撐腳、朝向和道具移動方向。實際動作依[品質規範](quality.md)驗收。
3. 背景可依獲准的校園照片改繪，固定地標透視、日照和色調。校名等文字用後製。真實團隊照片另置有權使用的圖框；無照片則先標示待補，不用生成學生照當紀錄。

## 聲音如何建立及再利用

三個音色是以 **Breeze TTS 2 在 Google Colab 的 NVIDIA L4 上設計的原創合成音色**。初次以文字描述生成 A/B 候選並試聽，小豆苗保留第一輪 A，阿忠與小義另外設計第二輪。三者 CFG 均為 4，核准參考版本 v001。這些紀錄沒有顯示拿真實學童的錄音模仿本人。若另行使用真人聲音，事前確認授權、用途及保管方式。

- 設計階段：用上表特徵組成音色指令，以同一段乾淨台灣國語短稿試錄。只調整試聽副本音量，保存未混音原檔。選音時比較語齡、自然度、咬字、重音及連續對話。
- 固定階段：逐一保存核准單人 WAV、實際逐字稿、聲線 ID、版本、引擎修訂、seed、CFG、雜湊與授權範圍。逐字聽寫驗證，舊紀錄的生成文字不一定等於實際讀音。不要把多人合聲、影片台詞或帶音樂的片段當成固定參考。
- 台詞階段：以固定音檔和正確參考文字進行參考語音合成，為每句提供新台詞。影片06乾音筆記本用的是 Breeze TTS 2；BreezyVoice 和 VoxCPM2 是其他路線，不能混稱。後續用 H3 進行影音生成和鎖音。
- 校音階段：以教育部[國語辭典簡編本](https://dict.concised.moe.edu.tw/)或[重編國語辭典修訂本](https://dict.revised.moe.edu.tw/)核對詞義、聲調與上下文。只改 TTS 試讀文字，保留顯示原文。比較 A/B，再回放前後句，更新真正採用的 WAV 和幀長。

每個角色的私人資料夾建議保留 approved.png、clean.png、turnaround.png、expressions.png、voice.wav、voice.txt、identity.json。後者記錄身份、版本、檔案雜湊與來源，不應放在公開倉庫。
