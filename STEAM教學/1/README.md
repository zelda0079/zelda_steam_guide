# 使用ADGUARD移除Steam Inventory Helper廣告

**<u><span style="color:#e64340">建議改用腳本Better_SEE_Inventory</span></u>**

https://scriptcat.org/zh-CN/script-show-page/9905

---

Steam Inventory Helper

https://chromewebstore.google.com/detail/steam-inventory-helper/cmeakgjggjdlcpncigglobpjbkabhmjl

一個用於輔助交易和物品管理的方便插件。

由於Steam Inventory Helper要移除廣告越來越麻煩，他把圖片加入了隨機碼變得更難移除，或是加大範圍就會連STEAM LOGO也移除了，本篇是教怎樣設定移除並更新。

1. 對ADGUARD右鍵->設置進去設置介面。
2. 選使用者規則。
3. 將這條輸入進去並儲存。

```
store.steampowered.com###global_header > div.content > div.logo:first-child > div:last-child > a[class*="__image"]:first-child > img
steamcommunity.com###global_header > div.content > div.logo:first-child > div:last-child > a[class*="__image"]:first-child > img
help.steampowered.com###global_header > div.content > div.logo:first-child > div:last-child > a[class*="__image"]:first-child > img
##div.stream-embed.stream-embed_collapsed:first-child > div.stream-embed__header.embed-header:first-child
###global_header .content .logo div[class*="remove-ads"]
```

4. 檢查一下
5. 如無意外應該成功。

本人只用ADGUARD，如果你要用其他ADBLOCK，請自行研究怎樣使用。
