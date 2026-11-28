# 赤色开源 mod / RedOpenSource

一套**完全原创**的 2D 图片与 3D 模型美术资源：阵营建筑、车辆、步兵、民用建筑、六种地形、特效、图标，以及机械金属风格的局内界面。

本 mod 是为 **VERA20K 国服联机平台 [ra20k.com](https://ra20k.com)** 制作的，**专属适配 [VERA20K 引擎](https://github.com/YuriPlanet/vera20k)**（依赖引擎的图片 / 3D 模型美术支持），在 ra20k.com 上可以直接联机使用。现在把美术部分开源出来，供大家学习、修改和二创。

作者：**白菜 / VERA20K 开发组**　·　协议：[CC BY-NC-SA 4.0](LICENSE)

| 盟军 | 苏联 | 尤里 |
|:--:|:--:|:--:|
| ![盟军建筑](screenshots/allied-buildings.webp) | ![苏联建筑](screenshots/soviet-buildings.webp) | ![尤里建筑](screenshots/yuri-buildings.webp) |

![苏联坦克与局内界面](screenshots/soviet-tanks-ui.webp)

> 以上均为 VERA20K 引擎里的实机截图，画面中所有建筑、单位、地面和界面都来自本仓库。

## 包含什么

| 类别 | 内容 |
|---|---|
| 建筑与单位 | 三个阵营的建筑、炮塔、动画，以及车辆、舰船、飞行器、步兵（`NAME.webp` + 阵营色遮罩 `NAME.mask.webp`） |
| 3D 模型 | 60 个单位的 glTF 模型（`NAME.glb`）及其阵营色遮罩，在引擎里用 `Model=` 加载 |
| 民用建筑 | 约 300 个民用/中立建筑和 60 余个配套动画 |
| 地形 | 温带、雪地、城市、新城市、沙漠、月球共六种地形的全部地块，另有墙、桥、树、矿等 |
| 图标 | 169 张建造栏图标（含精英版） |
| 界面 | 机械金属风格的侧边栏、光标、电力条等，打包为 `expandmd97.mix` |

所有彩色图片都是**无损 WebP**（由原始 PNG 无损转换，像素、帧数、帧间隔完全一致）；阵营色遮罩 `*.mask.webp` 只保留引擎实际读取的三类（阵营色 / 自发光 / 普通）。

## 仓库结构

```
mod/            素材本体：WebP 图片、GLB 模型、expandmd97.mix、mod.ini
ini-overlay/    7 份 INI 覆盖文件：只含本 mod 新增或修改的键
tools/          merge_ini.py：把覆盖文件合并到你自己的 INI 上
screenshots/    README 用的截图
LICENSE         CC BY-NC-SA 4.0 全文
```

## 怎么用

本仓库**不含**原版游戏的任何文件，需要你自己有一份《红色警戒 2：尤里的复仇》。

1. 把 `mod/` 里的全部文件复制到游戏目录（或 VERA20K 启动器的 Mod 目录）。
2. 从你自己的游戏里取出 `artmd.ini`、`temperatmd.ini`、`snowmd.ini`、`urbanmd.ini`、`urbannmd.ini`、`lunarmd.ini`、`desertmd.ini`（在 `ra2md.mix` 里的 `localmd.mix` 中，可以用 XCC Mixer 等工具提取），放进一个文件夹，例如 `retail-ini/`。
3. 运行合并脚本（只需要 Python 3，无第三方依赖）：

   ```
   python3 tools/merge_ini.py --retail retail-ini --out merged-ini
   ```

   它会把 `ini-overlay/` 里的新增键写进你的 INI，其余内容逐字节保持不变。
4. 把 `merged-ini/` 里的 7 个 INI 也放进游戏目录，覆盖原来的。

本 mod 专为 [VERA20K 引擎](https://github.com/YuriPlanet/vera20k) 适配：它依赖引擎的图片 / 3D 模型美术支持（`Picture=`、`Model=` 等键，见引擎仓库的 `docs/picture-model-art.md`），原版引擎和其他修改版引擎不能直接加载。素材的画布尺寸、帧数、文件名都和原版一致，不需要改引擎的加载逻辑。要联机游玩，直接上 [ra20k.com](https://ra20k.com) 即可。

## 协议

本仓库的全部图片、3D 模型和界面素材采用 **知识共享 署名-非商业性使用-相同方式共享 4.0 国际** 协议（[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans)）：

- **署名**：使用时请注明「赤色开源 mod / RedOpenSource，白菜 / VERA20K 开发组」，并附上本仓库链接。
- **非商业**：不得用于商业目的。
- **相同方式共享**：修改或二创后，请用同样的协议发布。

建议的署名写法：

> 美术资源：赤色开源 mod / RedOpenSource © 2026 白菜 / VERA20K 开发组，CC BY-NC-SA 4.0

`tools/merge_ini.py` 同样适用本协议。

## 声明

- 本 mod 的美术全部为原创，不包含、也不改自原版游戏的图片、模型或音频；`ini-overlay/` 只有本 mod 自己新增或修改的键。
- 本项目与 Electronic Arts 无关，也未获得其认可。《红色警戒》及相关名称归其权利人所有。
- 制作方式：借助 AI 图像生成配合程序化建模（体素化、参数化 3D 建模）与人工检查调整，并逐个放进引擎里核对。

---

## English

**RedOpenSource** is a fully original set of 2D pictures and 3D models (faction buildings, vehicles, infantry, civilian buildings, six terrain theaters, effects, cameo icons and a mechanical-metal in-game interface) made for the Chinese online platform [ra20k.com](https://ra20k.com) and written specifically for the [VERA20K engine](https://github.com/YuriPlanet/vera20k). It relies on the engine's picture / 3D-model art support and does not load in the original game or other engines.

- Author: Baicai / VERA20K team. License: **CC BY-NC-SA 4.0** (see [LICENSE](LICENSE)).
- `mod/` holds the art (lossless WebP, GLB, `expandmd97.mix`); `ini-overlay/` holds only the INI keys this mod adds or changes, so no game text is redistributed. Run `tools/merge_ini.py --retail <your own INIs> --out <dir>` to apply them to INIs from your own copy of the game.
- Not affiliated with or endorsed by Electronic Arts. You need your own copy of the original game.
