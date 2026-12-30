# PAYDAY: The Heist 新手入坑、漢化及MOD教學完全指南

## 更新相關

（關於20-Oct-2026 的更新）  

新版漢化連結：  
https://mega.nz/file/cEQEDSLI#n0SdEGVd8_5IMdrd4uvdEZTf0Erdh1jBqkkPiq6YXnw

http://pan.baidu.com/s/1skFk63F

提醒一下，DAHM/DorHUD也更新了，請去他們的群組下載  

## 新手入坑 

如果你是PD2玩家，不知道PD1是怎樣，可以看  
https://forum.gamer.com.tw/G2.php?bsn=20328&sn=116  
最主要是可以無限倒地，但倒計時會越來越短  
和1代少了一大堆魔法  

https://steamcommunity.com/app/24240/discussions/0/1759104257586450418/  
有各種各樣的說明和指南  

## 漢化 

PDLG漢化組製作 《收獲日：掠奪》(PAYDAY: The Heist) 漢化補丁 1.04  
這個應該是最新，最好的  

出處  
https://keylol.com/t141982-1-1  
大陸玩家下載（只有新版）  
http://pan.baidu.com/s/1skFk63F  

國際玩家下載新版：  
https://mega.nz/file/cEQEDSLI#n0SdEGVd8_5IMdrd4uvdEZTf0Erdh1jBqkkPiq6YXnw  

國際玩家下載(舊版，怕有人想要玩舊版)  
https://mega.nz/file/BVYi0ZJR#faEstZMTMVbxSygYVyF59W6YpxwjHduG9hLLsT9S-iA  

下載後覆蓋遊戲目錄，相當簡單易用  

## 核心MOD

以下三個互不兼容  
3選1  

PDTH BLT  
https://modworkshop.net/mod/19395  
PD1的BLT基本上沒人用  
甚至不少MOD也不再開發BLT版本  
我只是提一下  

PD2HOOK/ Harfatus' hook  
https://modworkshop.net/mod/14406  

 (原始地址已經找不到)  
只需要下面兩個文件，其他刪掉  
PD2Hook.yml (裡面有兩行用來運行該MOD的都刪除)  
IPHLPAPI.dll  
這東西用來運行一般LUA腳本的MOD  
PD2Hook.yml的編輯可以參考  
www.unknowncheats.me/forum/payday-2/121435-setting-up-payday-mods-z.html  
如果你沒看懂，可以結合下面的範例參考一下  
一般來說會用到KEYBIND的時候才用這個(即是按1個鍵來運行LUA腳本)  
下面說的DORHUD也能HOOK LUA  

DAHM/DorHUD  
主流核心MOD  
下載地址  
https://steamcommunity.com/groups/dahm4pd/discussions/3/600787749709172066/  
加入 DAHM/DorHUD 群組也能看到更多POST  
這個核心MOD用法也與BLT相似，把它本身放到遊戲目錄，把其他MOD(依賴DORHUD的)放到 遊戲目錄/mods 就行  

這是DorHUD的說明文件  
https://steamcommunity.com/groups/dahm4pd/discussions/2/1643167006268186778/  
DorHUD也能HOOK LUA，但是不能KEYBIND，可能需要做成MOD才可以  
需要在遊戲中到options > mods > mod manager > available mods > PD2HOOK COMBAT  
把功能開啟  
遊戲開啟時就能載入需要的LUA腳本，腳本放在 遊戲目錄/lib/lua 目錄之下  

如果你使用MOD出現CRASH遊戲關掉，可以參考  
%UserProfile%/AppData/Local/PAYDAY/crash.txt  
很容易看出原因  

## MOD分享 

Test Place (PD:TH)  
https://modworkshop.net/mod/35454  
試鎗用地圖  

Hitmarkers [DorHUD module]  
https://modworkshop.net/mod/16029  
擊中反饋MOD  

No Mercy Helper  
https://modworkshop.net/mod/34152  
類似PD2打劫銀行時那些平民的!  

Diamond Heist Detection Meter  
https://modworkshop.net/mod/34123  
類似PD2潛行被發現程度感應  

[DorHUD & BLT] Kill Counters  
https://modworkshop.net/mod/23530  
隊友擊殺統計  

WTFBM v1.2.2 - a HUD mod for PAYDAY 1  
https://modworkshop.net/mod/19303  
PD1最好用的HUD MOD, 而DORHUD事實上並不是HUD MOD  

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

灰色地帶的MOD，會改變遊戲難度，或是涉及作弊  

PD:TH Health Regen  
https://modworkshop.net/mod/19376  
不被攻擊時會回血，只能單人  

Solo Overdrill[单人OVD]  
https://modworkshop.net/mod/27472  
單人時也能進行OVD，不確定需不需要自己去站位一次，鑽開前門後要等一段時間才會開啟OVD  

瞬間OVD  
https://www.nexusmods.com/paydaytheheist/mods/1  
我試了沒效果，看了裡面也不符合DORHUD的寫法  

Isolation Helper [No Mercy] (PD:TH)  
https://modworkshop.net/mod/35522  
直接告訴你是那個房間  

Inspire (PD:TH) (DorHud)  
https://modworkshop.net/mod/25993  
PD2的遠救，CD不知道多長，但是不算很長  

better bots  
https://drive.google.com/file/d/1UGeyymTE2QBVYINDM3hh0eM_AU09y85Z/view  
裝了之後BOT就很強不會倒  
出處  
https://steamcommunity.com/app/24240/discussions/0/1636416951446578287/?ctp=2  
#58  

## 黑色MOD

**普遍認為作弊，是否使用自行考慮**

DLC和面具解鎖  
https://www.unknowncheats.me/forum/payday-the-heist/271604-dlc-mask-unlocker-mods.html  
DORHUD的PD2HOOK可用  

解鎖挑戰成就  
https://www.unknowncheats.me/forum/payday-the-heist/277351-script-lay-hands-challenge.html  
LUA腳本以KEYBIND形式  
https://www.unknowncheats.me/forum/payday-the-heist/125051-script-complete-challenges-payday-heist.html  
這是挑戰的ID，參考#8 202行開始  
有些挑戰要求多人，這遊戲已經沒人玩，有需要可以自行解決。  

## 最後 

如果你覺得這份指南有幫助，可以加入群組  
https://steamcommunity.com/groups/steam_buybuybuy  
和關注鑑賞家  
https://store.steampowered.com/curator/33923354/  
鑑賞家會在遊戲評論中分享一些我玩過遊戲的資源和攻略  
群組會提供免費和組合包遊戲的資訊  

如果想令更多人看到這個指南  
請幫忙加入最愛和按讚  
同時幫我的評論按個讚  
https://steamcommunity.com/id/zelda0079/recommended/24240  
謝謝！  
