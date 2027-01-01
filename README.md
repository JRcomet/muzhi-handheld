# 牧之掌机 Muzhi Handheld

[中文](#中文) | [English](#english)

## 下载 Download

| 版本 Version | 下载 Download | 要求 Requirements |
| --- | --- | --- |
| Mac | [muzhi-handheld-mac.zip](https://github.com/JRcomet/muzhi-handheld/releases/download/mac-4-3/muzhi-handheld-mac.zip) | Apple 芯片，macOS 15 以上<br>Apple silicon, macOS 15 or later |
| iPhone | [muzhi-handheld.ipa](https://github.com/JRcomet/muzhi-handheld/releases/download/build-2-1/muzhi-handheld.ipa) | iOS 18 以上，要用电脑安装<br>iOS 18 or later, installed from a computer |

## 中文

能在 Mac 和 iPhone 上玩 GBA、GBC 游戏的模拟器，导入英文版绿宝石后可以切换成 3D 画面。用 superdream 的源码编译，非官方，非商用。

安装步骤和测试情况写在发布说明里：[Mac 版](https://github.com/JRcomet/muzhi-handheld/releases/tag/mac-4-3)，[iPhone 版](https://github.com/JRcomet/muzhi-handheld/releases/tag/build-2-1)。

现在是测试版。安装包里不带游戏，请导入你自己合法持有的 .gba。

编译脚本在 [.github/workflows](.github/workflows)，Mac 版的改键代码在 [patches](patches)。每个版本用到的完整源码，都放在它的发布附件里。

原作者 [Anshu Chimala](https://github.com/achimala/superdream)，Mac 移植作者 [huseinzol05](https://github.com/huseinzol05/superdream-mac)。

只能非商用，不能收费。绿宝石 3D 部分是 PolyForm Noncommercial 1.0.0，画质包是 CC BY-NC 4.0，其余见安装包里的 Licenses 文件夹。

仓库里的编译脚本和改键代码用 [MIT 许可](LICENSE)，安装包不在这个范围里。

## English

Muzhi Handheld plays GBA and GBC games on Mac and iPhone. Import an English copy of Pokémon Emerald and you can switch to a 3D view. It is an unofficial, noncommercial build of superdream.

Install steps and test results are in the release notes: [Mac](https://github.com/JRcomet/muzhi-handheld/releases/tag/mac-4-3), [iPhone](https://github.com/JRcomet/muzhi-handheld/releases/tag/build-2-1).

This is a test build. No games are included. Import a .gba file that you legally own.

The build scripts are in [.github/workflows](.github/workflows) and the keyboard settings for the Mac version are in [patches](patches). The full source used for each version is attached to its release.

Original by [Anshu Chimala](https://github.com/achimala/superdream). Mac port by [huseinzol05](https://github.com/huseinzol05/superdream-mac).

Noncommercial use only, not for sale. The Emerald 3D code is licensed under PolyForm Noncommercial 1.0.0 and the graphics pack under CC BY-NC 4.0. The Licenses folder inside the app covers the rest.

The build scripts and the keyboard patch in this repository are under the [MIT license](LICENSE). The apps are not covered by it.
