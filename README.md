# 为读者写清楚 · Write for the Reader

把同一份材料写给不同的人，重点也会变。值班同事需要知道先查什么、怎样判断恢复，客户更关心现在能做什么、什么时候能再试。这个插件让助手先弄清读者的处境，再决定保留哪些信息。

A portable writing skill for Codex and compatible agents. It helps readers make decisions, follow explanations and verify outcomes. [English guide](README.en.md)

## 看一个例子

原始记录是“导出模块修复已上线。抽查 3 份日报正常，月报还没测。旧版导出还可以用。”

写给准备发月报的同事，可以这样写。

> 今天发月报先用旧版导出。新版修复后只抽查了 3 份日报，月报还没测。切换前，用相同日期范围分别导出一份新旧月报，核对行数和合计金额。发现差异就保留两份文件，继续用旧版。

这里保留了抽查范围，也给出了验证办法。把“3 份日报正常”写成“导出已全面恢复”，就会让收件人误判。

## 安装

需要支持 `codex plugin add` 的 Codex。插件本身只有文本和配置文件，无需 API 密钥、第三方服务或常驻程序。以下方法任选一种。

**从 GitHub 安装**，在终端运行

```sh
codex plugin marketplace add LupinnHuang/write-for-the-reader
codex plugin add write-for-the-reader@reader-tools
```

**从本地安装**，下载整个仓库并解压到打算保留的目录。Windows 用户可以双击 `install-windows.cmd`。脚本会调用本机 Codex 注册当前目录、安装插件并显示状态。其他平台也可以在解压后的仓库根目录运行

```sh
codex plugin marketplace add .
codex plugin add write-for-the-reader@reader-tools
```

本地安装依赖这个目录，移动前请先卸载。若已有同名来源，先用 `codex plugin marketplace list` 核对路径，避免装到另一份副本。

**只使用写作规则**，可把 [技能目录](plugins/write-for-the-reader/skills/write-for-the-reader) 整个复制到兼容 Agent Skills 的客户端指定位置，也可直接阅读 [SKILL.md](plugins/write-for-the-reader/skills/write-for-the-reader/SKILL.md)。已有同名技能时，保留一份即可。

## 验证和使用

运行 `codex plugin list --marketplace reader-tools --json`。找到 `write-for-the-reader@reader-tools`，确认 `installed` 和 `enabled` 都是 `true`。打开新会话，试着输入

> 请用 $write-for-the-reader 把这段话改成给顾客的短信，限 60 字。门店今天 14 点恢复营业，线上订单还在补录，已经付款的人不用重新下单。

检查短信有没有写清恢复时间和已付款顾客该做什么，是否凭空承诺了补录完成时间。

插件允许客户端按任务自动选择技能，实际触发取决于客户端。希望每轮都遵循这些规则时，可将下句加入自己的自定义指令。安装过程不会改写已有指令。

> 每轮开始前考虑读者需要做的判断或行动，优先使用 $write-for-the-reader。交付前核实事实和结果，补上关键步骤，删除多余的解释。

## 卸载

```sh
codex plugin remove write-for-the-reader@reader-tools
codex plugin marketplace remove reader-tools
```

若另外添加过自定义指令，按需手动移除那一段。

## 开发与打包

在仓库根目录用 Python 3.9 或更高版本运行 `python tools/check.py` 校验清单、路径和技能内容。加上 `--pack` 可在 `dist/` 生成两份 ZIP，分别用于本地安装和只接受插件目录的客户端。脚本只打包列出的发布文件，不收集本机配置。

[插件格式](https://developers.openai.com/plugins/build/plugins) · [MIT 许可证](LICENSE)
