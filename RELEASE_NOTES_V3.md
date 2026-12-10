# v3.0.0 鈥?妯″瀷宸ュ叿绾?
鍙戝竷鏃ユ湡锛?026-12-10

## 閲嶇偣

v3 寮€濮嬶紝椤圭洰涓荤嚎浠庘€滄暟鎹牸寮忚鍙栤€濊浆鍚?*妯″瀷瀵煎叆/瀵煎嚭涓庢父鎴忓唴钀藉湴**銆?
婕旂ず瑙嗛锛?
<https://www.bilibili.com/video/BV1UGCjznEGA/>

## 鏂板

### Blender 鈫?娓告垙妯″瀷

- `model_tools/blender_rig_export.py`
  - `.blend` 缃戞牸/UV/娉曠嚎/楠ㄩ/Vertex Group 鏉冮噸瀵煎嚭涓?rig JSON銆?- `model_tools/rig_import.py`
  - rig JSON 鈫?娓告垙 SPK锛?  - 澶?subpart銆佹潗璐?`SkinningRemapping`銆乣BlIdx/BlW`銆乁V/娉曠嚎锛?  - 绂荤嚎涓€鑷存€ф牎楠屻€?- `model_tools/rig_uv_fill.py`
  - blockout 妯″瀷鎸夌洰鏍囬楠煎潎鍊?UV 涓存椂濉壊銆?
### 鑷埗绀轰緥鍧﹀厠

- 绀轰緥妯″瀷锛歚examples/t34_custom/`
  - 608 椤剁偣 / 1120 涓夎 / 47 楠紱
  - 22 涓礋閲嶈疆銆? 鏉″饱甯︺€佽溅浣?鐐/鐐锛?  - Blender 婧愭枃浠躲€丟LB銆乺ig JSON銆佹埅鍥俱€?- 娓告垙鍐咃細閫氳繃 T-80X 鏂拌矾寰勫湪 T-80UK 鍗￠潰鏄剧ず銆?
### 鏂拌矾寰?
- 楠岃瘉 `newpath_install.py` 瀹屾暣閰嶆柟锛?  - mesh 鏂拌妭鐐癸紱
  - skeleton 鍚岄暱搴?leaf 鏀瑰悕锛?  - 11 灞?NDF ASCII + UTF-16锛?  - texobject 鍚屾銆?- 鎴愬姛妗堜緥锛歍-80U 鈫?T-80X銆?- 鏂板澶辫触鍒嗘瀽锛歚docs/model/NEWPATH_T34_ANALYSIS.md`
  锛圱-34 鍘熷崱鐗囨柊璺緞宕╂簝浜?`WarGame3+0x146dbe2 / TMeshLifeOwner`锛夈€?
### 璐村浘

- `model_tools/tgv.py`锛歍GV 鈫?DDS 瑙ｇ爜銆?- `model_tools/texture_flower_test.py`锛氳姳绾?TGV 鐢熸垚/鍐欏叆/鎭㈠銆?- 鍏抽敭缁撹锛?  - 鍙敼 TGV 涓嶆樉绀猴紱
  - 蹇呴』鍚屾 `mesh_all.ppk` textureproxy 鏉＄洰锛?  - TGV + PPK 涓€璧锋敼鍚庣孩钃濆儚绱犺糠褰╁彲瑙併€?
### 瀹¤

- `model_tools/model_audit.py`
- `model_tools/mesh_materials.py`
- `model_tools/ndf.py`
- `model_tools/edat_write.py`
- `model_tools/p3_new_path.py` 绛夋柊璺緞渚濊禆銆?
## 绀轰緥缁撴灉

![T-80UK 鏄剧ず鑷埗 T-34 妯″瀷涓庣孩钃濊糠褰(docs/model/images/t80uk_redblue.png)

## 宸茬煡闄愬埗

- T-34/85 鍘熷崱鐗囦笉鑳界洿鎺ユ寚鍚戞柊璺緞锛汿-34 鏈夊叡浜?skeleton leaf銆?  2-subpart 楂樻ā涓?LOD/texobject 缁勫悎锛屼細鍦?`TMeshLifeOwner` 宕╂簝銆?- 褰撳墠浜や粯浣跨敤 T-80UK 鍗￠潰鎵胯浇鑷埗 T-34 妯″瀷銆?- 绾㈣摑杩峰僵宸查獙璇佸彲瑙侊紱澶嶆潅 UV/鏉愯川缁戝畾浠嶆湭瀹屽叏瑙ｅ喅銆?- 灞ュ甫/璐熼噸杞彧楠岃瘉闈欐€佹樉绀猴紝鎴樻枟鍐呰繍鍔ㄦ湭楠岃瘉銆?- 宸ュ叿涓殑 `ROOT`/`GAME` 甯搁噺鍙兘浠嶆寚鍚戝紑鍙戞満璺緞锛岃法鏈哄櫒浣跨敤闇€淇敼銆?- 鍙戝竷鍖呬笉鍖呭惈娓告垙璧勪骇锛涢渶瑕佽嚜澶囨鐗堟父鎴忋€?
## 鍙戝竷鍖?
`BigMek_ModelToolchain_v3.0.0.zip` 鍖呭惈锛?
- `model_tools/`锛氭ā鍨嬩富绾垮伐鍏凤紱
- `docs/model/`锛氭ā鍨嬫妧鏈。妗堬紱
- `examples/t34_custom/`锛氱ず渚嬪潶鍏嬫ā鍨嬶紱
- `README.md`銆乣CHANGELOG.md`銆乣LICENSE`銆乣THIRD_PARTY_NOTICES.md`銆?
涓嶅寘鍚父鎴?`.dat` / `.spk` / 绾圭悊 / 瀛樻。銆?
