# 生成環境與來源追溯

## 三師爸的工作流用在哪裡

有參考。原專案以三師爸（山獅霸）的 [shanshiba-workflow-colab](https://github.com/mathruffian-dot/shanshiba-workflow-colab/tree/c66f267c1fb10807fb80ea431c0324bac2251f9a) 為主參考，曾取得原始碼及編劇、Rap Battle、Blender 預演相關技能。32 GB 顯存／64 GB RAM 方案供配置比較。角色教學的乾淨灰底展示方式也用於定妝。這些紀錄無法證明全部技能曾在影片06執行。

實際製作另有 Muse.ai 前期素材、獨立 TTS、Colab 上的 ComfyUI 與 H3 鎖音圖、本機分層合成與逐格修補。以下是原片可追溯的設定。上游程式、模型和教學素材請向各來源取得，部署前重新核對授權、地域、用途及目前版本相容性。其他 Agent 可換引擎，仍需交付相同的乾音、畫格、設定與驗收證據。

## 一輪運算的邊界

1. 先在本機備妥核准輸入、輸出檔名、測試案例、最長時間和總預算。取得授權再配置。原片用過 Colab 高記憶體 L4，曾實測主機約 53 GiB RAM、顯存 23034 MiB。每次查實際機型、空間、費率、機房與模型限制。無法確認地域就不要下載或執行受限模型。
2. 單台計費，從配置時計入安裝、下載和閒置。用剩餘 CU 除以即時每小時費率估算可用時間，與時間上限取較短者，預留保存與關機時間。模型放暫存。TTS、H3、大型 ASR 串行，換階段先卸載再查 RAM 和顯存。
3. 先用小片測通輸入、推理、封裝、複製、解碼與雜湊。每鏡成功就把採用片、乾音、首幀、API 圖、版本、種子、起訖幀及報告存回私有持久目錄。中斷先核對最後成功檔。連線失敗要區分配額、排隊、記憶體、程式參數與傳檔錯誤。
4. 完成、達限或環境不符，按授權條件正式釋放。Colab 檢查執行階段清單與費率，若能查詢，記錄 assignmentsCount 和 consumptionRateHourly 均為 0 及時間。關閉分頁不能證明釋放。查不到時標示待確認。

## 乾音

先依[聲音設計](cast.md)取得授權的固定樣音與完全相符的逐字稿。原片使用 [Breeze TTS 程式](https://github.com/breezeblue-ai/breeze-tts/tree/6eba901d1845353802652c708a4740fdfc5baa75) 與 [Breeze-TTS-2 權重](https://huggingface.co/BreezeBlue/Breeze-TTS-2/tree/3e28c5151381a722f1d8661b4118c298caa77aa4)。依該版本安裝說明準備環境後，Colab 單句呼叫形如下方，請替換樣音、逐字稿和台詞。

```bash
python /content/breeze-tts/infer.py /content/breeze-tts-2 \
  --ref-audio ref.wav --ref-text "與樣音完全一致的文字" \
  --text "一起來看看我們的校園！" --output L001.wav
ffprobe -v error -show_entries stream=sample_rate,channels,duration L001.wav
```

保留 24 kHz 原音。需要時另轉單聲道 48 kHz，記錄取樣率及長度。原片部分乾音實測 24 kHz，最終混音為 48 kHz 單聲道。先聽句子再排幀。H3 的鎖音輸入是已排好的聲音，不會替你呼叫指定 TTS。

## H3 單鏡實例 G15

依 [ComfyUI](https://github.com/Comfy-Org/ComfyUI/tree/e19f5e957964737da3e80fc54cd21f190a9c7ef3) 與 [ExactAudioLock](https://github.com/badgids/ComfyUI-H3-ExactAudioLock/tree/559196913108ca9bb58abf6f1a3d06be369532e9) 的安裝說明準備節點。從 [Comfy-Org 的 H3 快照](https://huggingface.co/Comfy-Org/MiniMax-H3/tree/4b53a35191437de05370da548e59aeabe2a5a09a) 核對下列檔案，按 ComfyUI models 子目錄放置。

```text
diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors
text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors
vae/minimax_h3_video_vae_int8_convrot.safetensors
vae/minimax_h3_audio_vae_fp32.safetensors
loras/minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors
```

1. 在節點套件中找 workflows/standalone/04_ref2v_exact_lock_load_audio.json，載入介面。先確認節點及模型下拉選單都可用，替換素材與文字，另存工作流及 API 格式供重跑。
2. LoadImage 載入首幀，MiniMaxH3ReferenceToVideo 設 1184×672、158 格。LoadAudio 接 MiniMaxH3TimedAudio，start_frame 0、gain_db 0。ExactAudioLock 使用 sum 混合、error 溢出策略，保留 AddGuide 引導。聲音超長先重排，不默默切尾字。
3. LoRA 強度 1，RandomNoise 種子 2026121815，simple 排程 4 步，denoise 1，取樣器 res_multistep。解碼後 ImageCrop 從 (16,8) 取 1152×656，CreateVideo 以 24 fps 配鎖定音訊。
4. 這段剪輯偏移 5 格、採用 142 格。同步檢查音畫偏移與末字，再按版面合成到全高清。新片按實際台詞長度、構圖和節點支援的幀數重算，不能把這組數字套用全片。
