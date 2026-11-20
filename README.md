# Day21 — OpenStreetMap 的人行細節

最新版 v2：走路看見的城市。道路為淡色背景，以不同符號呈現步道、行人街、階梯及過街位置；點選查看原始 OSM 標記。

下載專案後開啟 index.html，或執行 `python3 -m http.server 8783` 後開啟本目錄。圖層為真實 OSM 資料，無需外部底圖。

## 資料與授權
© OpenStreetMap contributors，ODbL 1.0。Geofabrik 臺灣快照 2026-11-09。保留擷取後 PBF 及全部處理後資料；來源、範圍與限制詳見 [DATA-NOTES.txt](DATA-NOTES.txt)。臺灣縣市界及捷運代表點來源亦見說明。vendor Leaflet 保留原套件授權。

## 重現
建立 Python 環境並安裝 requirements-lock.txt，執行 scripts/build.py，再執行 scripts/package.py。前端大檔拆成每批一萬筆的 JS，沒有抽樣或新增地物，避免 GitHub 單檔大小限制。圖面仍載入全量約110MB，手機效能未驗證。

## 限制
412510個要素不是相同數量的實體設施。未記錄不等於設施不存在；不作安全評分或導航。地下與地面同圖呈現，來源有樓層標記時可點選查看。未證實連通性或當下通行狀態。

截圖與驗收：evidence/ui-v2.json。文章：facebook-review-zh.txt。公開程式不代表文章審稿通過。
