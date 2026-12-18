# D2ScriptViewer

[Español](README.md) · [English](README.en.md) · **简体中文**

> **测试版翻译**：简体中文界面和本说明由 AI（Claude）辅助翻译，尚未经过以中文为母语的人审校，可能有不准确或不自然的地方。欢迎在 [GitHub](https://github.com/BOTProT800/D2ScriptViewer/issues) 上提交 issue 或 pull request 来指正。

**Darksiders II Deathinitive Edition**（PC）中 `media\scripts.obsp` 的桌面查看与编辑工具，使用 Python 编写，只依赖标准库和 tkinter。

它可以显示文件中的 7,862 个对象，编辑它们的值和结构，创建新字符串，查看并修补已编译脚本，导出为 JSON 和 CSV，并以相同的 `.obsp` 格式保存，同时保留一份原始文件的完整备份。所有功能都已在游戏中测试过。

键盘快捷键和常见的修改内容见英文版的[模组制作指南](GUIA_MODDER.en.md)（指南没有中文版）。

## 开始之前

- **第一次覆盖保存** `scripts.obsp` 时，工具会创建 `scripts.original.obsp`：它是该文件原样的精确副本，已校验且只读，永远不会被覆盖。“文件 → 恢复原始备份…”可以把它恢复回来。
- **保存前请关闭 Darksiders II**。游戏运行时文件被占用，无法写入。
- **Steam**（“验证游戏文件的完整性”或游戏更新）会恢复原始文件，你的更改也会随之消失。请先用“文件 → 导出补丁…”保存一个补丁，以便之后重新应用。
- 请小步修改并测试：游戏中的许多值没有文档说明其含义。

## 下载和运行

每个发布版本（release）都提供 `D2ScriptViewer.exe`，这是一个独立的 Windows 可执行文件，不需要安装 Python，双击即可运行。也可以从源代码运行，需要 Windows 上的 Python 3.10 或更高版本，无需安装任何包：

```powershell
python -m d2scriptviewer
```

## 界面语言

- 界面提供英语、西班牙语和简体中文。在选择其他语言之前，程序以英语启动。
- 在“Idioma / Language / 语言”菜单中选择“简体中文”，界面会立即切换，不会关闭窗口，也不会丢失未保存的更改，并且会记住你的选择。
- `D2SV_LANG=zh-hans` 只在当前会话中使用简体中文，不会保存这一设置。
- 命令行和可执行文件的自检报告只有西班牙语。打开和保存文件的对话框，以及消息框中的按钮，跟随 Windows 的语言。

## 路径和“转到路径”（Ctrl+G）

- 在中文界面中，脚本的固定行和键值对的子项以中文显示和复制，例如 `ui_core/pausemenu · 函数.onInit.0x004E`。
- Ctrl+G 在所有界面中都接受三种语言的写法：`函数.onInit.0x004E`、`Functions.onInit.0x004E` 和 `Funciones.onInit.0x004E` 都可以。游戏自己的名称（字段、对象、函数）永远不会改变。

  | 中文 | English | Español |
  |---|---|---|
  | `版本`、`符号`、`路径哈希`、`组`、`名称`、`基类` | `Version`, `Symbols`, `Path hash`, `Group`, `Name`, `Base class` | `Versión`, `Símbolos`, `Hash de ruta`, `Grupo`, `Nombre`, `Clase base` |
  | `成员`、`初始值`、`函数`、`状态`、`参数` | `Members`, `Initial values`, `Functions`, `States`, `Parameters` | `Miembros`, `Valores iniciales`, `Funciones`, `Estados`, `Parámetros` |
  | `键`、`值`（键值对的子项）、`(根)` | `key`, `value`, `(root)` | `clave`, `valor`, `(raíz)` |

- 路径中的分隔符必须是半角的：`.`、`[`、`]`，以及对象和属性之间的 ` · ` 或 `::`。全角的 `。`、`．`、`［`、`：` 不被接受。最简单的办法是用右键菜单中的“复制属性路径”或“复制完整路径”，然后粘贴。
- 补丁文件中始终保存西班牙语的写法，因此用任何一种语言创建的补丁都可以在其他语言中应用。

## 游戏数据

本仓库不包含任何游戏数据：`*.obsp` 已被排除，测试使用合成的测试数据。

## 许可证

MIT。见 [LICENSE](LICENSE) 和 [CREDITS.md](CREDITS.md)。
