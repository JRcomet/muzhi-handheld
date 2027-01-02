# 牧之掌机 Muzhi Handheld

[中文](#中文) | [English](#english)

## 下载 Download

| 版本 Version | 下载 Download | 要求 Requirements |
| --- | --- | --- |
| Mac | [muzhi-handheld-mac.zip](https://github.com/JRcomet/muzhi-handheld/releases/download/mac-13-1/muzhi-handheld-mac.zip) | Apple 芯片，macOS 15 以上<br>Apple silicon, macOS 15 or later |
| iPhone | [muzhi-handheld.ipa](https://github.com/JRcomet/muzhi-handheld/releases/download/build-11-1/muzhi-handheld.ipa) | iOS 18 以上，要用电脑安装<br>iOS 18 or later, installed from a computer |

## 中文

Mac 和 iPhone 上的 GBA、GBC 模拟器。导入英文版绿宝石后可以切换成 3D 画面，3D 画面显示中文。用 superdream 的源码编译，非官方，非商用。

安装步骤和测试情况写在发布说明里：[Mac 版](https://github.com/JRcomet/muzhi-handheld/releases/tag/mac-13-1)，[iPhone 版](https://github.com/JRcomet/muzhi-handheld/releases/tag/build-11-1)。

现在是测试版。安装包里不带游戏，请导入你自己合法持有的 .gba。

3D 画质包约 978 MB，由 App 从原作者的 GitHub 下载。[里面没有任天堂的模型](https://github.com/achimala/superdream#replace-the-placeholders)，宝可梦和训练家是原作者自己做的占位造型，长得和原版不一样。

### 哪些是中文

中文由 App 显示，游戏文件一个字都不改，用的还是没改过的英文版绿宝石。打过汉化补丁的游戏只能玩原版画面，开不了 3D。

| 内容 | 语言 |
| --- | --- |
| App 界面，3D 画面里的菜单、战斗、背包、宝可梦、图鉴、商店、宝可梦中心、地名 | 中文 |
| 剧情对话 | 默认英文，导入语言包后是中文 |
| 原版画面、玩家名字、昵称、3D 场景贴图里的字 | 英文 |

系统是中文就自动显示中文，也可以在设置里切换。

剧情翻译不在安装包里。设置里可以导入语言包，格式和 [superdream-lang-packs](https://github.com/JoeyZ1105/superdream-lang-packs) 相同，那边的剧情译文来自民间汉化，用之前先看它的许可说明。

发现错字或者没翻的地方，可以[提一个 issue](https://github.com/JRcomet/muzhi-handheld/issues)。词条都在 [localization/zh-Hans.json](localization/zh-Hans.json)，直接改这个文件也行。

### 仓库里有什么

| 位置 | 内容 |
| --- | --- |
| [.github/workflows](.github/workflows) | 编译脚本，在 GitHub 的云端 Mac 上运行 |
| [patches](patches) | 对原项目代码的改动：中文显示、Mac 版的键位和战斗菜单、升级面板 |
| [localization](localization) | 中文词条 |
| [tests](tests) | 编译前检查词条，编译后测 Mac 版的存档 |

每个版本用到的完整源码，都放在它的发布附件里。

### 来源和许可

原作者 [Anshu Chimala](https://github.com/achimala/superdream)，Mac 移植作者 [huseinzol05](https://github.com/huseinzol05/superdream-mac)，中文界面改自 [JoeyZ1105](https://github.com/JoeyZ1105/superdream) 的版本，官方中文名来自 [PokéAPI](https://github.com/PokeAPI/pokeapi)。

App 只能非商用，不能收费。绿宝石 3D 部分是 PolyForm Noncommercial 1.0.0，画质包是 CC BY-NC 4.0，其余见安装包里的 Licenses 文件夹。

仓库里的编译脚本、改键代码和 App 界面的中文用 MIT 许可。绿宝石部分的补丁跟着原代码用 PolyForm Noncommercial 1.0.0，宝可梦等官方中文名用 PokéAPI 的许可，具体范围见 [LICENSE](LICENSE)。

## English

Muzhi Handheld plays GBA and GBC games on Mac and iPhone. Import an English copy of Pokémon Emerald and you can switch to a 3D view, in English or Simplified Chinese. It is an unofficial, noncommercial build of superdream.

Install steps and test results are in the release notes: [Mac](https://github.com/JRcomet/muzhi-handheld/releases/tag/mac-13-1), [iPhone](https://github.com/JRcomet/muzhi-handheld/releases/tag/build-11-1).

This is a test build. No games are included. Import a .gba file that you legally own.

The app downloads the 3D graphics pack, about 978 MB, from the original author's GitHub. [It contains no Nintendo models](https://github.com/achimala/superdream#replace-the-placeholders), so the Pokémon and trainers are placeholders and look different from the originals.

### Simplified Chinese

The app shows the Chinese text itself and never changes your game file. You still need an unmodified English copy of Emerald. Copies with a translation patch play with the original graphics only.

| Text | Language |
| --- | --- |
| The app, and the menus, battles, Bag, Pokémon, Pokédex, shops, Pokémon Centers and place names of the 3D view | Chinese |
| Story dialogue | English, or Chinese after you import a language pack |
| The original screen, player names, nicknames and lettering inside the 3D artwork | English |

The app follows the language of your device. You can switch in Settings.

Story translations are not included. Settings can import a language pack in the format of [superdream-lang-packs](https://github.com/JoeyZ1105/superdream-lang-packs). The story text there comes from a fan translation, so read its license note first.

Found a typo or something in English? [Open an issue](https://github.com/JRcomet/muzhi-handheld/issues), or edit [localization/zh-Hans.json](localization/zh-Hans.json).

### What is in this repository

| Folder | Contents |
| --- | --- |
| [.github/workflows](.github/workflows) | Build scripts, which run on GitHub's Macs |
| [patches](patches) | Changes to the original code: Chinese text, keyboard settings and a battle menu for the Mac, and the level-up card |
| [localization](localization) | The Chinese words |
| [tests](tests) | Word checks before each build, and save tests for the Mac version |

The full source used for each version is attached to its release.

### Credits and licenses

Original by [Anshu Chimala](https://github.com/achimala/superdream). Mac port by [huseinzol05](https://github.com/huseinzol05/superdream-mac). The Chinese interface is adapted from the work of [JoeyZ1105](https://github.com/JoeyZ1105/superdream), and the official Chinese names come from [PokéAPI](https://github.com/PokeAPI/pokeapi).

The apps are for noncommercial use only and not for sale. The Emerald 3D code is under PolyForm Noncommercial 1.0.0 and the graphics pack is under CC BY-NC 4.0. The Licenses folder inside each app covers the rest.

In this repository, the build scripts, the keyboard patch and the Chinese text of the app are under the MIT license. The patch for the Emerald code stays under PolyForm Noncommercial 1.0.0, and the official names are under the license of PokéAPI. [LICENSE](LICENSE) lists what covers what.
