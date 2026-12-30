# PAYDAY: The Heist 新手入坑、漢化及MOD教學完全指南

## 更新相關

（關於20-Oct-2026 的更新）<br>

新版漢化連結：<br>
https://mega.nz/file/cEQEDSLI#n0SdEGVd8_5IMdrd4uvdEZTf0Erdh1jBqkkPiq6YXnw

http://pan.baidu.com/s/1skFk63F

提醒一下，DAHM/DorHUD也更新了，請去他們的群組下載<br>

## 新手入坑 

如果你是PD2玩家，不知道PD1是怎樣，可以看<br>
https://forum.gamer.com.tw/G2.php?bsn=20328&sn=116<br>
最主要是可以無限倒地，但倒計時會越來越短<br>
和1代少了一大堆魔法<br>

https://steamcommunity.com/app/24240/discussions/0/1759104257586450418/<br>
有各種各樣的說明和指南<br>

## 漢化 

PDLG漢化組製作 《收獲日：掠奪》(PAYDAY: The Heist) 漢化補丁 1.04<br>
這個應該是最新，最好的<br>

出處<br>
https://keylol.com/t141982-1-1<br>
大陸玩家下載（只有新版）<br>
http://pan.baidu.com/s/1skFk63F<br>

國際玩家下載新版：<br>
https://mega.nz/file/cEQEDSLI#n0SdEGVd8_5IMdrd4uvdEZTf0Erdh1jBqkkPiq6YXnw<br>

國際玩家下載(舊版，怕有人想要玩舊版)<br>
https://mega.nz/file/BVYi0ZJR#faEstZMTMVbxSygYVyF59W6YpxwjHduG9hLLsT9S-iA<br>

下載後覆蓋遊戲目錄，相當簡單易用<br>

## 核心MOD

以下三個互不兼容<br>
3選1<br>

PDTH BLT<br>
https://modworkshop.net/mod/19395<br>
PD1的BLT基本上沒人用<br>
甚至不少MOD也不再開發BLT版本<br>
我只是提一下<br>

PD2HOOK/ Harfatus' hook<br>
https://modworkshop.net/mod/14406<br>

 (原始地址已經找不到)<br>
只需要下面兩個文件，其他刪掉<br>
PD2Hook.yml (裡面有兩行用來運行該MOD的都刪除)<br>
IPHLPAPI.dll<br>
這東西用來運行一般LUA腳本的MOD<br>
PD2Hook.yml的編輯可以參考<br>
www.unknowncheats.me/forum/payday-2/121435-setting-up-payday-mods-z.html<br>
如果你沒看懂，可以結合下面的範例參考一下<br>
一般來說會用到KEYBIND的時候才用這個(即是按1個鍵來運行LUA腳本)<br>
下面說的DORHUD也能HOOK LUA<br>

DAHM/DorHUD<br>
主流核心MOD<br>
下載地址<br>
https://steamcommunity.com/groups/dahm4pd/discussions/3/600787749709172066/<br>
加入 DAHM/DorHUD 群組也能看到更多POST<br>
這個核心MOD用法也與BLT相似，把它本身放到遊戲目錄，把其他MOD(依賴DORHUD的)放到 遊戲目錄/mods 就行<br>

這是DorHUD的說明文件<br>
https://steamcommunity.com/groups/dahm4pd/discussions/2/1643167006268186778/<br>
DorHUD也能HOOK LUA，但是不能KEYBIND，可能需要做成MOD才可以<br>
需要在遊戲中到options > mods > mod manager > available mods > PD2HOOK COMBAT<br>
把功能開啟<br>
遊戲開啟時就能載入需要的LUA腳本，腳本放在 遊戲目錄/lib/lua 目錄之下<br>

如果你使用MOD出現CRASH遊戲關掉，可以參考<br>
%UserProfile%/AppData/Local/PAYDAY/crash.txt<br>
很容易看出原因<br>

## MOD分享 

Test Place (PD:TH)<br>
https://modworkshop.net/mod/35454<br>
試鎗用地圖<br>

Hitmarkers [DorHUD module]<br>
https://modworkshop.net/mod/16029<br>
擊中反饋MOD<br>

No Mercy Helper<br>
https://modworkshop.net/mod/34152<br>
類似PD2打劫銀行時那些平民的!<br>

Diamond Heist Detection Meter<br>
https://modworkshop.net/mod/34123<br>
類似PD2潛行被發現程度感應<br>

[DorHUD & BLT] Kill Counters<br>
https://modworkshop.net/mod/23530<br>
隊友擊殺統計<br>

WTFBM v1.2.2 - a HUD mod for PAYDAY 1<br>
https://modworkshop.net/mod/19303<br>
PD1最好用的HUD MOD, 而DORHUD事實上並不是HUD MOD<br>

## PD2Hook.yml 範例 

```
Config:
OutputMode: 3
OutputFile: PD2Hook.log
PrintOffsets: false
ExtraCols: 10
ExtraRows: 10
#The line below is optional, If you don't know what it is for, comment
it out or remove it.
FirstRunScript: LUA\newtests.lua
# Format is - [KeyCode, ScriptFile]
KeyBindings:
- [VK_F1, LUA\somescript.lua]
- [VK_F2, LUA\somescript.lua]
- [VK_F3, LUA\somescript.lua]
- [VK_F4, LUA\somescript.lua]
- [VK_F5, LUA\somescript.lua]
- [VK_F6, LUA\somescript.lua]
- [VK_F7, LUA\somescript.lua]
- [VK_F8, LUA\somescript.lua]
- [VK_F9, LUA\somescript.lua]
# This would give you a "run last script" key on F10
- [VK_F10, '*']
# This would give you a global toggle key on F11.
- [VK_F11, '']
- [0x7B, LUA\somescript.lua]
- [0xDC, LUA\somescript.lua]
- [0x21, LUA\somescript.lua]
- [0x22, LUA\somescript.lua]
- [0x7A, LUA\somescript.lua]
#Persist scripts are optional, if you don't know what they are,
remove/comment the entire section below.
#IF YOU DIDN'T READ THE LINE ABOVE THIS ONE YOU ARE A ♥♥♥♥♥♥♥ MORON.
PersistScripts:
- [CarryStackerSetupDone, LUA\\carrystackerinit.lua]
#PostRequireScripts are optional too, see the README for what their
purpose is. comment it out otherwise.
PostRequireScripts:
- [lib/managers/playermanager, LUA\playermanagerhack.lua]
#CloseScripts are again, optional, see the README, yadda yadda.
CloseScripts:
- LUA\statesaver.lua
```

## 灰色MOD分享 

灰色地帶的MOD，會改變遊戲難度，或是涉及作弊<br>

PD:TH Health Regen<br>
https://modworkshop.net/mod/19376<br>
不被攻擊時會回血，只能單人<br>

Solo Overdrill[单人OVD]<br>
https://modworkshop.net/mod/27472<br>
單人時也能進行OVD，不確定需不需要自己去站位一次，鑽開前門後要等一段時間才會開啟OVD<br>

瞬間OVD<br>
https://www.nexusmods.com/paydaytheheist/mods/1<br>
我試了沒效果，看了裡面也不符合DORHUD的寫法<br>

Isolation Helper [No Mercy] (PD:TH)<br>
https://modworkshop.net/mod/35522<br>
直接告訴你是那個房間<br>

Inspire (PD:TH) (DorHud)<br>
https://modworkshop.net/mod/25993<br>
PD2的遠救，CD不知道多長，但是不算很長<br>

better bots<br>
https://drive.google.com/file/d/1UGeyymTE2QBVYINDM3hh0eM_AU09y85Z/view<br>
裝了之後BOT就很強不會倒<br>
出處<br>
https://steamcommunity.com/app/24240/discussions/0/1636416951446578287/?ctp=2<br>
#58<br>

## 黑色MOD

**普遍認為作弊，是否使用自行考慮**<br>

DLC和面具解鎖<br>
https://www.unknowncheats.me/forum/payday-the-heist/271604-dlc-mask-unlocker-mods.html<br>
DORHUD的PD2HOOK可用<br>

解鎖挑戰成就<br>
https://www.unknowncheats.me/forum/payday-the-heist/277351-script-lay-hands-challenge.html<br>
LUA腳本以KEYBIND形式<br>
https://www.unknowncheats.me/forum/payday-the-heist/125051-script-complete-challenges-payday-heist.html<br>
這是挑戰的ID，參考#8 202行開始<br>
有些挑戰要求多人，這遊戲已經沒人玩，有需要可以自行解決。<br>

## 最後 

如果你覺得這份指南有幫助，可以加入群組<br>
https://steamcommunity.com/groups/steam_buybuybuy<br>
和關注鑑賞家<br>
https://store.steampowered.com/curator/33923354/<br>
鑑賞家會在遊戲評論中分享一些我玩過遊戲的資源和攻略<br>
群組會提供免費和組合包遊戲的資訊<br>

如果想令更多人看到這個指南<br>
請幫忙加入最愛和按讚<br>
同時幫我的評論按個讚<br>
https://steamcommunity.com/id/zelda0079/recommended/24240<br>
謝謝！<br>
