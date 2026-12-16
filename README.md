# TouchStage · 双屏演示

在平板上挑页和分步讲解，支持白板、笔记和双指控页。演讲倒计时，按观众页复盘两轮用时。

![双屏演示界面](docs/preview.png)

## 在 Mac 上安装

1. 打开支持在线安装此插件的 [Mipad DP Touch](https://github.com/InYvn/mipad-dp-touch) 2.5.0 或更高版本。
2. 进入「扩展」→「全部」，找到「双屏演示」，点「安装」。核对来源为 `InYvn/TouchStage`，确认「下载并安装」。
3. 点「打开」。以后从同一张卡片点「更新」，也能从菜单栏的「插件」打开或收起。

插件在宿主内运行，独立发布版本。安装和更新由宿主完成，无需手动下载文件或更换平板模块。

## 试一试

不接平板也能打开内置练习稿，编排讲解顺序、添加笔记和计时排练。接入扩展屏后再选择观众屏，确认后开始放映。

放映需要平板和另一块独立屏幕。讲稿、提示和批注的显示范围以放映前的选择为准。

## 数据与权限

读取自选讲稿、白板、步骤、笔迹、对照笔记和内置练习。确认后放映。双指控页需另行开启，限平板前台控场窗口。个人笔记仅随「导出对照」写入 PDF。本机取字只处理选中的画笔笔迹。本次保留两轮用时汇总。主动复制时写入本机剪贴板。

## 开发与发布

使用 Python 3.10 或更高版本。构建和基础测试只依赖标准库，运行界面需要宿主提供的 macOS 环境和插件 API。

```sh
python3 -m unittest discover -s tests
python3 tools/make_plugin_zip.py
```

本仓库已包含所需模块和资源。更改版本时，同步修改 [plugin.json](plugin/plugin.json) 和 [入口模块](plugin/touchstage_plugin/__init__.py) 中的 `VERSION`，更新[版本记录](CHANGELOG.md)，再运行上述命令。

为对应提交创建 `vX.Y.Z` 的正式 GitHub Release，上传 `dist/touchstage-plugin-X.Y.Z.zip`，将构建命令输出的文件名及 SHA-256 整行写入发布说明。宿主按仓库、版本、文件名和摘要核对安装包。

代码最初来自 [Mipad DP Touch](https://github.com/InYvn/mipad-dp-touch/tree/8424a6f7c47de86c1cc4d7847a5414c9ad98bd0c/plugins/touchstage)，按 [MIT 许可证](LICENSE) 开源。

### 维护练习稿

插件已包含三页「沿海慢行」练习稿。编辑图稿时可安装 ReportLab，并向 [生成脚本](tools/build_demo.py) 提供 Noto Sans SC 的 TrueType 字体文件。

```sh
python3 tools/build_demo.py --font /path/to/NotoSansSC.ttf --output plugin/touchstage_plugin/practice.pdf
```

普通打包和运行无需安装 ReportLab。
