這個指令是用來在鑑賞家領取單一遊戲。

免得有人亂領。



在瀏覽器先登入STEAM後，按STEAM首頁下F12，選Console

第1次使用CONSOLE的話，要先輸入allow pasting

如圖 

![](https://github.com/zelda0079/zelda_steam_guide/blob/main/STEAM%E6%95%99%E5%AD%B8/%E9%91%91%E8%B3%9E%E5%AE%B6%E9%81%8A%E6%88%B2%E9%A0%98%E5%8F%96%E6%8C%87%E4%BB%A4/console.png?raw=true)

然後輸入下面指令

```
async function acceptCuratorGame(clanId, appId) {
  if (!clanId || !appId) {
    console.error('請提供完整的 clanId 與 appId 參數');
    return;
  }

  const url = `https://store.steampowered.com/curator/${clanId}/admin/ajaxrespondtooffer`;
  const formData = new URLSearchParams({
    sessionid: g_sessionID,
    appid: String(appId),
    response: '1' // 1 = 接受 (Accept), 2 = 不感興趣 / 婉拒
  });

  try {
    const res = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8'
      },
      body: formData.toString()
    });
    const text = await res.text();
    console.log(`[Clan: ${clanId}] AppID ${appId} 狀態：`, res.status, text);
  } catch (err) {
    console.error(`[Clan: ${clanId}] AppID ${appId} 發生錯誤：`, err);
  }
}
```

最後輸入執行指令

```
// 呼叫範例：acceptCuratorGame(鑑賞家ID, 遊戲APPID)
acceptCuratorGame('鑑賞家ID', '遊戲APPID');
```
