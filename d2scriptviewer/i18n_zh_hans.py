# SPDX-FileCopyrightText: 2026 BOTProT800
# SPDX-License-Identifier: MIT

"""Catálogo en chino simplificado de la interfaz (fase 13).

Misma forma que :mod:`.i18n_en`: ``MESSAGES`` va del texto español del código a su
traducción, y un término del vocabulario lleva su contexto, ``(contexto, texto)``.
``PLURALS`` va de ``(singular, plural)`` en español a las dos formas en chino, que son
iguales: el chino no tiene plural, y el número lleva clasificador (``3 个元素``).

Es una traducción asistida, en beta: la hizo Claude con el glosario de abajo, aprobado por
el usuario el 2026-12-16 a partir de su retrotraducción al español. Se agradecen
correcciones de hablantes nativos; un término se cambia en todas sus apariciones.

Glosario (español → chino):

- objeto 对象 · propiedad 属性 · campo 字段 · clase 类 · valor 值 · clave 键
- lista 列表 · mapa 映射 · tupla 元组 · par 键值对 · pares 键值对列表 · elemento 元素 · entrada 条目
- cadena 字符串 · nombre 名称 · referencia 引用 · nulo 空值 · tramo 区段 · hueco 槽位
- script compilado 已编译脚本 · literal 字面量 · miembro 成员 · función 函数 · estado 状态
- símbolo 符号 · opcode 操作码 · instrucción 指令 · desensamblado 反汇编 · banderas 标志
- hash 哈希 · blob 数据块 · cabecera 头部 · índice 索引 · offset 偏移量 · identidad 标识
- copia del original 原始备份 · original de Steam Steam 原版 · copia rotativa 轮换备份
- parche 补丁 · base 基准文件 · cambio 更改 (3 处更改) · cambios pendientes 待保存的更改
- guardar 保存 · restaurar 恢复 · revertir 还原 · duplicar 创建副本 · copiar 复制
- eliminar 删除 · quitar 移除 · rellenar 填充 · verificar 校验 · comprobar 验证 · buscar 查找

Tipografía: puntuación china de ancho completo en la prosa (，。：；？！（）) y comillas
“…”; un espacio entre un carácter chino y letras latinas o números; ningún espacio junto a
la puntuación china. Siguen en ASCII los marcadores, las rutas, los hashes, las teclas y
los nombres del juego, y la raíz de una ruta, ``(根)``, porque Ctrl+G la reconoce por «(».
"""

from __future__ import annotations

MESSAGES: dict[object, str] = {
    # --- Vocabulario: etiquetas de las rutas («ruta») ---------------------------------------
    ("ruta", "(raíz)"): "(根)",
    ("ruta", "clave"): "键",
    ("ruta", "valor"): "值",
    ("ruta", "Versión"): "版本",
    ("ruta", "Símbolos"): "符号",
    ("ruta", "Hash de ruta"): "路径哈希",
    ("ruta", "Grupo"): "组",
    ("ruta", "Nombre"): "名称",
    ("ruta", "Clase base"): "基类",
    ("ruta", "Miembros"): "成员",
    ("ruta", "Valores iniciales"): "初始值",
    ("ruta", "Funciones"): "函数",
    ("ruta", "Estados"): "状态",
    ("ruta", "Parámetros"): "参数",
    # --- Vocabulario: la columna Tipo («tipo») ----------------------------------------------
    ("tipo", "cadena"): "字符串",
    ("tipo", "nombre"): "名称",
    ("tipo", "referencia"): "引用",
    ("tipo", "nulo"): "空值",
    ("tipo", "objeto"): "对象",
    ("tipo", "lista"): "列表",
    ("tipo", "pares"): "键值对列表",
    ("tipo", "mapa"): "映射",
    ("tipo", "tupla"): "元组",
    ("tipo", "par"): "键值对",
    ("tipo", "tramo"): "区段",
    ("tipo", "función"): "函数",
    ("tipo", "parámetro"): "参数",
    ("tipo", "fin"): "结束",
    ("tipo", "método"): "方法",
    ("tipo", "llamada"): "调用",
    ("tipo", "línea"): "行",
    ("tipo", "tipo {number}"): "类型 {number}",
    # --- Vocabulario: la categoría de un objeto («categoría») -------------------------------
    ("categoría", "Instancia"): "实例",
    ("categoría", "Tipo {kind}"): "类型 {kind}",
    # --- Filas del panel de propiedades -----------------------------------------------------
    "{name} (script, grupo {group})": "{name}（脚本，组 {group}）",
    "sin código": "无代码",
    "función · {params} · {size:,} bytes": "函数 · {params} · {size:,} 字节",
    "sin valor por defecto · banderas 0x{flags:02X}": "无默认值 · 标志 0x{flags:02X}",
    "{count:,} (ver pestaña Script)": "{count:,}（见“脚本”选项卡）",
    "la raíz": "根节点",
    # --- Búsqueda en el objeto y lista de objetos -------------------------------------------
    "(cualquiera)": "（任意）",
    "Todos los tipos": "所有类型",
    ("agrupar", "Carpeta"): "文件夹",
    ("agrupar", "Ruta"): "路径",
    ("agrupar", "Tipo"): "类型",
    # --- Ventana principal ------------------------------------------------------------------
    "Sin archivo": "未打开文件",
    "Abre un scripts.obsp con Archivo → Abrir (Ctrl+O)": "请通过“文件 → 打开”（Ctrl+O）打开 scripts.obsp",
    "Visor y editor de scripts.obsp — Darksiders II Deathinitive Edition":
        "scripts.obsp 查看与编辑工具 — Darksiders II Deathinitive Edition",
    "{dirty}{name}{app} {version} — scripts.obsp de Darksiders II Deathinitive Edition":
        "{dirty}{name}{app} {version} — Darksiders II Deathinitive Edition 的 scripts.obsp",
    "{app} {version}\n\nVisor y editor de scripts.obsp de Darksiders II Deathinitive Edition.\n\nLicencia MIT · BOTProT800":
        "{app} {version}\n\nDarksiders II Deathinitive Edition 的 scripts.obsp 查看与编辑工具。\n\nMIT 许可证 · BOTProT800",
    "Selecciona un objeto en el panel de la izquierda.": "请在左侧面板中选择一个对象。",
    "Indexando referencias y cadenas en segundo plano…": "正在后台为引用和字符串建立索引…",
    "Espera a que termine la operación en curso para cambiar el idioma": "请等待当前操作完成后再切换语言",
    "Idioma de la interfaz: {language}": "界面语言：{language}",
    # --- Menús ------------------------------------------------------------------------------
    "Archivo": "文件",
    "Abrir…": "打开…",
    "Guardar": "保存",
    "Guardar como…": "另存为…",
    "Ctrl+Mayús+S": "Ctrl+Shift+S",
    "Restaurar original…": "恢复原始备份…",
    "Exportar a JSON y CSV…": "导出为 JSON 和 CSV…",
    "Exportar parche…": "导出补丁…",
    "Aplicar parche…": "应用补丁…",
    "Copia rotativa de la versión anterior (últimas {count})": "轮换备份上一版本（保留最近 {count} 个）",
    "Salir": "退出",
    "Editar": "编辑",
    "Deshacer": "撤销",
    "Rehacer": "重做",
    "Deshacer: {action}": "撤销：{action}",
    "Rehacer: {action}": "重做：{action}",
    "Editar valor": "编辑值",
    "Revertir objeto": "还原对象",
    "Estructura": "结构",
    "Duplicar elemento": "创建元素副本",
    "Eliminar elemento": "删除元素",
    "Supr": "Del",
    "Subir": "上移",
    "Bajar": "下移",
    "Poner a nulo": "设为空值",
    "Rellenar nulo con un objeto…": "用对象填充空值…",
    "Cambios pendientes…": "待保存的更改…",
    "Buscar": "查找",
    "Buscar en el objeto": "在对象中查找",
    "Buscar en todo el archivo…": "在整个文件中查找…",
    "Ctrl+Mayús+F": "Ctrl+Shift+F",
    "Ir": "转到",
    "Atrás": "后退",
    "Adelante": "前进",
    "Alt+Izquierda": "Alt+←",
    "Alt+Derecha": "Alt+→",
    "Ir a la ruta…": "转到路径…",
    "Ayuda": "帮助",
    "Acerca de": "关于",
    # --- Deshacer y rehacer -----------------------------------------------------------------
    "Editar {label}": "编辑 {label}",
    "Revertir {label}": "还原 {label}",
    "Duplicar {label}": "为 {label} 创建副本",
    "Eliminar {label}": "删除 {label}",
    "Subir {label}": "上移 {label}",
    "Bajar {label}": "下移 {label}",
    "Poner a nulo {label}": "将 {label} 设为空值",
    "Rellenar {label}": "填充 {label}",
    "Aplicar {name}": "应用 {name}",
    "Deshecho: {description}": "已撤销：{description}",
    "Rehecho: {description}": "已重做：{description}",
    # --- Guardar ----------------------------------------------------------------------------
    "Espera a que termine el guardado": "请等待保存完成",
    "(«No» los descarta.)": "（选择“否”将放弃这些更改。）",
    "¿Guardarlos antes de abrir otro archivo?": "打开其他文件前要保存吗？",
    "¿Guardarlos antes de salir?": "退出前要保存吗？",
    "{copy} ya existe y no se tocará.": "{copy} 已存在，不会被改动。",
    "Antes se creará {copy}: copia exacta del archivo actual, verificada y de solo lectura.":
        "将先创建 {copy}：当前文件的精确副本，已校验且只读。",
    "Vas a sobrescribir {target} en la instalación del juego.\n\n• {copy_note}\n• Darksiders II debe estar cerrado.\n"
    "• «Verificar integridad» de Steam devolverá el original.\n\n¿Guardar?":
        "即将覆盖游戏安装目录中的 {target}。\n\n• {copy_note}\n• Darksiders II 必须处于关闭状态。\n"
        "• Steam 的“验证游戏文件的完整性”会恢复原始文件。\n\n要保存吗？",
    "… y {count:,} más": "… 还有 {count:,} 项",
    "Avisos antes de guardar:\n{warnings}\n\n¿Guardar de todos modos?": "保存前的警告：\n{warnings}\n\n仍要保存吗？",
    "Guardando {name}…": "正在保存 {name}…",
    "No se guardó el archivo.\n\n{message}": "文件未保存。\n\n{message}",
    "No se pudo abrir el archivo.\n\n{message}": "无法打开文件。\n\n{message}",
    "Los archivos *.original.obsp son copias del original y nunca se sobrescriben. Elige otro nombre.":
        "*.original.obsp 文件是原始备份，永远不会被覆盖。请换一个名称。",
    "Copia del original (original de Steam): solo «Guardar como»": "原始备份（Steam 原版）：只能“另存为”",
    "Copia del original: solo «Guardar como»": "原始备份：只能“另存为”",
    "Original de Steam": "Steam 原版",
    "Modificado (copia del original en {copy})": "已修改（原始备份位于 {copy}）",
    "No es el original de Steam y no hay copia del original": "不是 Steam 原版，且没有原始备份",
    "{name} está abierto por otro programa. Cierra Darksiders II y vuelve a intentarlo.":
        "{name} 正被其他程序占用。请关闭 Darksiders II 后重试。",
    "Guardado {name}: {size:,} bytes, SHA-256 {sha}…": "已保存 {name}：{size:,} 字节，SHA-256 {sha}…",
    "Copia del original creada: {copy} (original de Steam), verificada y de solo lectura.":
        "已创建原始备份：{copy}（Steam 原版），已校验且只读。",
    "Copia del original creada: {copy} (archivo previo, que ya venía modificado), verificada y de solo lectura.":
        "已创建原始备份：{copy}（之前的文件，此前已被修改），已校验且只读。",
    "La copia del original ({copy}) ya existía y no se ha tocado.": "原始备份（{copy}）已存在，未被改动。",
    "Versión anterior guardada en {folder}\\{name}.": "上一版本已保存到 {folder}\\{name}。",
}

PLURALS: dict[tuple[str, str], tuple[str, str]] = {
    ("{count:,} objeto  •  {size}  •  SHA-256 {sha}…", "{count:,} objetos  •  {size}  •  SHA-256 {sha}…"):
        ("{count:,} 个对象  •  {size}  •  SHA-256 {sha}…",) * 2,
    ("Hay {count:,} cambio sin guardar.", "Hay {count:,} cambios sin guardar."): ("有 {count:,} 处未保存的更改。",) * 2,
    ("{count:,} elemento", "{count:,} elementos"): ("{count:,} 个元素",) * 2,
    ("{count:,} parámetro", "{count:,} parámetros"): ("{count:,} 个参数",) * 2,
    ("{count} función", "{count} funciones"): ("{count} 个函数",) * 2,
    ("{count} miembro", "{count} miembros"): ("{count} 个成员",) * 2,
    ("{count} valor", "{count} valores"): ("{count} 个值",) * 2,
    ("{count} estado", "{count} estados"): ("{count} 个状态",) * 2,
}


def _merge(target: dict, section: dict) -> None:
    """Añade una sección a ``target``; la misma clave con otra traducción es un error."""
    for key, value in section.items():
        if target.get(key, value) != value:
            raise ValueError(f"Dos traducciones distintas para {key!r}")
        target[key] = value


# --- Secciones por módulo -------------------------------------------------------------------

# edits.py: validación y avisos
_merge(MESSAGES, {
    "Los valores de tipo {type} no se pueden editar todavía": "暂不支持编辑 {type} 类型的值",
    "Escribe un número entero": "请输入整数",
    "{text} no cabe en un int32": "{text} 无法用 int32 表示",
    "{text} ocupa más de 32 bits": "{text} 超过 32 位",
    "«{text}» no es un número entero (usa dígitos o 0x seguido de hexadecimal)":
        "“{text}”不是整数（请使用数字，或 0x 加十六进制数）",
    "{number} está fuera del rango de int32 ({minimum} … {maximum})": "{number} 超出了 int32 的范围（{minimum} … {maximum}）",
    "Escribe un número": "请输入数字",
    "No se admiten NaN ni infinitos": "不允许 NaN 或无穷大",
    "«{text}» no es un número": "“{text}”不是数字",
    "{text} no cabe en un float32 (máximo ±{maximum:.7g})": "{text} 无法用 float32 表示（最大 ±{maximum:.7g}）",
    "Escribe true o false": "请输入 true 或 false",
    "Solo se admiten caracteres ASCII": "只允许 ASCII 字符",
    "La cadena no puede contener el carácter nulo": "字符串不能包含空字符",
    "La cadena supera los {count:,} caracteres": "字符串超过 {count:,} 个字符",
    "Aún se está construyendo el diccionario de cadenas; espera unos segundos": "仍在构建字符串字典，请稍等几秒",
    "«{text}» tiene el mismo hash ({hash:016X}) que «{other}», que ya está en el archivo: el juego no podría distinguirlas":
        "“{text}”与文件中已有的“{other}”哈希相同（{hash:016X}）：游戏将无法区分二者",
    "«{text}» no aparece en el archivo: es una cadena nueva (hash {hash:016X}). El juego solo la reconocerá si existe algo con ese nombre, como un recurso o una animación.":
        "“{text}”未出现在文件中：这是一个新字符串（哈希 {hash:016X}）。只有存在同名的内容（例如某个资源或动画）时，"
        "游戏才能识别它。",
    "«{name}»": "“{name}”",
    "Ojo: en el archivo está {names}, que solo difiere en mayúsculas, y el hash las distingue.":
        "注意：文件中有{names}，仅大小写不同，而哈希会区分大小写。",
    "Los valores de tipo {type} no se editan escribiendo": "{type} 类型的值不能通过输入来编辑",
    "Se guardará como float32 {value} · hex {raw}": "将保存为 float32 {value} · 十六进制 {raw}",
    "Se guardará como float32 {value} (exacto {exact}) · hex {raw}": "将保存为 float32 {value}（精确值 {exact}） · 十六进制 {raw}",
    "Cadena conocida · hash {hash:016X}": "已知字符串 · 哈希 {hash:016X}",
    "Cadena nueva, no aparece en el archivo · hash {hash:016X} · ojo: existe «{other}»":
        "新字符串，未出现在文件中 · 哈希 {hash:016X} · 注意：已有“{other}”",
    "Cadena nueva, no aparece en el archivo · hash {hash:016X}": "新字符串，未出现在文件中 · 哈希 {hash:016X}",
    "el campo se llama «{field}»": "字段名为“{field}”",
    "el valor actual ({value}, 0x{raw:08X}) parece un hash": "当前值（{value}，0x{raw:08X}）看起来像哈希",
    "{first} y {second}": "{first}；{second}",
    "Esta propiedad parece un identificador: {reasons}. Cambiarla puede romper enlaces que el juego resuelve por ese valor.":
        "此属性看起来像标识符：{reasons}。修改它可能会破坏游戏通过该值解析的关联。",
    "Solo las listas y los mapas admiten añadir, quitar o mover elementos": "只有列表和映射支持添加、移除或移动元素",
})
_merge(PLURALS, {
    ("{count:,} carácter ASCII (antes {before:,})", "{count:,} caracteres ASCII (antes {before:,})"):
        ("{count:,} 个 ASCII 字符（原为 {before:,}）",) * 2,
})

# document.py: rutas y operaciones
_merge(MESSAGES, {
    "Una ruta ocupa una sola línea": "路径只能占一行",
    "La ruta lleva un carácter invisible (U+{code:04X}): bórralo": "路径中有不可见字符（U+{code:04X}）：请删除它",
    "El archivo guardado no tiene los mismos objetos que el documento": "保存的文件与文档的对象不一致",
    "En los scripts compilados solo se editan, sin cambiar tamaños, los literales int, float y bool y los valores por defecto e iniciales de esos tipos":
        "已编译脚本中只能编辑 int、float 和 bool 字面量，以及这些类型的默认值和初始值，且不能改变大小",
    "Escribe una ruta, como MoveStates[44].JumpImpulse, o el objeto delante: death/playercommon_movestates · MoveStates[44].JumpImpulse":
        "请输入路径，例如 MoveStates[44].JumpImpulse，或在前面加上对象："
        "death/playercommon_movestates · MoveStates[44].JumpImpulse",
    "Falta el objeto antes de «{separator}»": "“{separator}”前缺少对象",
    "Para ir a una propiedad de otro objeto, sepáralos con « · »: {location}":
        "要转到另一个对象的属性，请用“ · ”分隔：{location}",
    "No hay ningún objeto «{name}». Parecidos: {similar}": "没有名为“{name}”的对象。相似的有：{similar}",
    "No hay ningún objeto «{name}»": "没有名为“{name}”的对象",
    "No existe ningún objeto {identity} en este archivo": "此文件中不存在对象 {identity}",
    "Los scripts compilados son de solo lectura": "已编译脚本是只读的",
    "Solo los elementos de una lista o las entradas de un mapa se pueden duplicar, quitar o mover (las tuplas tienen tamaño fijo)":
        "只有列表的元素或映射的条目可以创建副本、移除或移动（元组的大小是固定的）",
    "Solo un objeto o una referencia (fuera de tuplas y de claves) puede pasar a nulo":
        "只有对象或引用（不在元组和键中）可以设为空值",
    "Ese ejemplo ya no está donde lo registró el índice (el objeto cambió al guardar). Vuelve a abrir el archivo para actualizar el índice.":
        "该示例已不在索引记录的位置（对象在保存时发生了变化）。请重新打开文件以更新索引。",
    "Ahí no hay un nulo": "那里没有空值",
    "Un nulo solo se rellena con un objeto o una referencia": "空值只能用对象或引用填充",
    "Este objeto no es un script compilado": "此对象不是已编译脚本",
})

# formats/bod.py: errores de formato y Ctrl+G
_merge(MESSAGES, {
    "Referencia a un nombre no definido ({index}) en 0x{pos:x}": "0x{pos:x} 处引用了未定义的名称（{index}）",
    "Marca de nombre desconocida 0x{marker:02X} en 0x{pos:x}": "0x{pos:x} 处有未知的名称标记 0x{marker:02X}",
    "Tipo de clase desconocido 0x{kind:02X} en 0x{pos:x}": "0x{pos:x} 处有未知的类类型 0x{kind:02X}",
    "Modo {mode} desconocido en la secuencia 0x{tag:02X} de 0x{pos:x}": "0x{pos:x} 处的 0x{tag:02X} 序列中有未知的模式 {mode}",
    "Cadena 05 sin la marca 0xFF en 0x{pos:x}": "0x{pos:x} 处的 05 字符串缺少 0xFF 标记",
    "Tag desconocido 0x{tag:02X} en 0x{pos:x}": "0x{pos:x} 处有未知的标签 0x{tag:02X}",
    "No es un blob BOD: falta la firma 'BOD\\xFD'": "不是 BOD 数据块：缺少签名 'BOD\\xFD'",
    "El blob BOD está truncado": "BOD 数据块被截断",
    "El blob BOD tiene {count} bytes de más o de menos": "BOD 数据块多出或缺少 {count} 字节",
    "Nombre demasiado largo ({count} bytes)": "名称过长（{count} 字节）",
    "Tipo de clase desconocido 0x{kind:02X}": "未知的类类型 0x{kind:02X}",
    "Un número BOD ocupa exactamente 4 bytes": "BOD 数字正好占 4 字节",
    "Modo {mode} desconocido en la secuencia 0x{tag:02X}": "0x{tag:02X} 序列中有未知的模式 {mode}",
    "Cadena demasiado larga ({count} bytes)": "字符串过长（{count} 字节）",
    "Valor BOD desconocido: {kind}": "未知的 BOD 值：{kind}",
    "No se puede copiar un {kind}": "无法复制 {kind}",
    "Un {kind} no tiene hijos": "{kind} 没有子项",
    "Falta el «]» que cierra el índice": "缺少闭合索引的“]”",
    "Falta el número entre los corchetes, como [0]": "方括号中缺少数字，例如 [0]",
    "Entre corchetes va un número, como [0], y «{text}» no lo es (los índices por nombre no están disponibles)":
        "方括号中应为数字，例如 [0]，而“{text}”不是数字（不支持按名称索引）",
    "Ese índice es demasiado grande para cualquier lista": "该索引超出了任何列表的大小",
    "Sobra un «]» sin su «[»": "多了一个没有对应“[”的“]”",
    "Falta un nombre de campo tras el «.»": "“.”后缺少字段名",
    "Una ruta empieza por un nombre de campo, no por «{char}»": "路径应以字段名开头，而不是“{char}”",
    "Se esperaba «.» o «[» antes de «{char}»": "“{char}”前应为“.”或“[”",
    "un mapa": "映射",
    "una tupla": "元组",
    "una lista de pares": "键值对列表",
    "una lista": "列表",
    "{names} o {last}": "{names}或{last}",
    "«{name}» puede ser {spellings} en {where}: escríbelo con sus mayúsculas":
        "“{name}”在 {where} 中可能是{spellings}：请按正确的大小写输入",
    "«{name}» no es el comienzo de ninguna instrucción de {where}: la anterior es {previous}":
        "“{name}”不是 {where} 中任何指令的开头：前一条指令是 {previous}",
    "«{name}» no es el comienzo de ninguna instrucción de {where}": "“{name}”不是 {where} 中任何指令的开头",
    "«{name}» no es un campo de {where}. Parecidos: {similar}": "“{name}”不是 {where} 的字段。相似的有：{similar}",
    "«{name}» no es un campo de {where}": "“{name}”不是 {where} 的字段",
    "Hay {count} campos «{name}» en {where}: se eligió el primero": "{where} 中有 {count} 个“{name}”字段：已选择第一个",
    "«{step}» no vale aquí: {where} es un objeto y sus campos van por nombre":
        "“{step}”在此无效：{where} 是对象，其字段按名称访问",
    "«{step}» no vale aquí: {where} es {container} y se esperaba un índice, como [0]":
        "“{step}”在此无效：{where} 是{container}，应使用索引，例如 [0]",
    "«{step}» no existe: {where} no tiene elementos": "“{step}”不存在：{where} 没有元素",
    "«{step}» no vale aquí: {where} es un par y solo tiene .{key} y .{value}":
        "“{step}”在此无效：{where} 是键值对，只有 .{key} 和 .{value}",
    "«{step}» no vale aquí: {where} es un valor ({type}) y no tiene hijos":
        "“{step}”在此无效：{where} 是值（{type}），没有子项",
})
_merge(PLURALS, {
    ("«{step}» no existe: {where} tiene {count:,} elemento, de [0] a [{last}]",
     "«{step}» no existe: {where} tiene {count:,} elementos, de [0] a [{last}]"):
        ("“{step}”不存在：{where} 共有 {count:,} 个元素，范围为 [0] 到 [{last}]",) * 2,
})

# formats/script.py, bytecode.py, obsp.py y binary.py: errores de formato
_merge(MESSAGES, {
    "cabecera de script": "脚本头部",
    "Número de símbolos imposible: {count}": "符号数量不可能为 {count}",
    "versión {version}, se esperaba {expected}": "版本为 {version}，应为 {expected}",
    "longitud máxima declarada {declared}, real {real}": "声明的最大长度为 {declared}，实际为 {real}",
    "el hash de ruta no coincide con el del índice": "路径哈希与索引中的不一致",
    "grupo {group}, el índice dice {expected}": "组为 {group}，索引中为 {expected}",
    "El hash {hash:016X} no está en la tabla de símbolos del script": "哈希 {hash:016X} 不在脚本的符号表中",
    "Un valor del script define un nombre nuevo en 0x{pos:X}": "脚本中的值在 0x{pos:X} 处定义了新名称",
    "El código de una función se sale del blob": "函数代码超出了数据块",
    "El script está truncado": "脚本被截断",
    "El script tiene {count} bytes de más": "脚本多出 {count} 字节",
    "«{name}» no está en la tabla de símbolos del script": "“{name}”不在脚本的符号表中",
    "El miembro {name} no concuerda con sus banderas": "成员 {name} 与其标志不符",
    "Una función vacía no tiene código que desensamblar": "空函数没有可反汇编的代码",
    "Opcode desconocido 0x{opcode:02X} en 0x{pos:X}": "0x{pos:X} 处有未知的操作码 0x{opcode:02X}",
    "Nombre sin NUL final en 0x{pos:X}": "0x{pos:X} 处的名称缺少结尾的 NUL",
    "Instrucción truncada en 0x{pos:X}": "0x{pos:X} 处的指令被截断",
    "Código truncado": "代码被截断",
    "Opcode desconocido 0x{opcode:02X}": "未知的操作码 0x{opcode:02X}",
    "Nombre en línea demasiado largo ({count} bytes)": "内联名称过长（{count} 字节）",
    "Un literal numérico ocupa 4 bytes": "数字字面量占 4 字节",
    "El archivo es demasiado corto para ser un OBSP": "文件太短，不可能是 OBSP",
    "No es un archivo OBSP: falta la firma 'OBSP'": "不是 OBSP 文件：缺少签名 'OBSP'",
    "La cabecera OBSP apunta fuera del archivo": "OBSP 头部指向文件之外",
    "tabla de cadenas": "字符串表",
    "La tabla de cadenas no termina donde dice la cabecera": "字符串表的结束位置与头部所述不符",
    "El blob del objeto {identity} sale del archivo": "对象 {identity} 的数据块超出了文件",
    "objeto {position}: offset 0x{offset:x}, se esperaba 0x{expected:x}": "对象 {position}：偏移量为 0x{offset:x}，应为 0x{expected:x}",
    "el último blob acaba en 0x{end:x} y el archivo en 0x{size:x}": "最后一个数据块结束于 0x{end:x}，而文件结束于 0x{size:x}",
    "Hay distinto número de entradas que de blobs": "条目数与数据块数不一致",
    "Falta la cadena del hash 0x{hash:016X}": "缺少哈希 0x{hash:016X} 对应的字符串",
    "El archivo resultante supera los 4 GiB que admite el índice": "生成的文件超过了索引支持的 4 GiB",
    "Rango inválido en {label}": "{label} 中的范围无效",
    "Lectura fuera de rango en {label}: 0x{start:x} + {count} > 0x{end:x}": "{label} 中的读取越界：0x{start:x} + {count} > 0x{end:x}",
})

# binary.py
_merge(MESSAGES, {
    "datos": "数据",
})

# diffing.py y validation.py: cambios pendientes y comprobaciones al guardar
_merge(MESSAGES, {
    ("cambio", "valor"): "值",
    ("cambio", "reemplazado"): "已替换",
    ("cambio", "añadido"): "已添加",
    ("cambio", "eliminado"): "已删除",
    ("cambio", "movido"): "已移动",
    ("cambio", "lista"): "列表",
    "objeto {name}": "对象 {name}",
    "{type} de {value}": "{type}（{value}）",
    "posición [{index}]": "位置 [{index}]",
    "{container}[{index}] (posición original)": "{container}[{index}]（原位置）",
    "{location}: la referencia {identity} no apunta a ningún objeto del archivo":
        "{location}：引用 {identity} 未指向文件中的任何对象",
    "{location}: claves repetidas ({keys}). Cambia la clave de la entrada duplicada antes de guardar.":
        "{location}：键重复（{keys}）。请在保存前修改重复条目的键。",
    "{location}: el campo {name} se repite ({values}) y antes no se repetía":
        "{location}：字段 {name} 出现重复（{values}），之前没有重复",
})

# search.py: búsqueda global
_merge(MESSAGES, {
    ("coincidencia", "ruta"): "路径",
    ("coincidencia", "nombre"): "名称",
    ("coincidencia", "carpeta"): "文件夹",
    ("coincidencia", "clase"): "类",
    ("coincidencia", "símbolo"): "符号",
    ("coincidencia", "valor"): "值",
    ("coincidencia", "campo"): "字段",
})

# saving.py: guardar y restaurar
_merge(MESSAGES, {
    "No se puede guardar todavía:\n{problems}": "暂时无法保存：\n{problems}",
    "No se pudo construir el archivo: {error}": "无法生成文件：{error}",
    "El archivo construido no se puede volver a leer: {error}": "生成的文件无法重新读取：{error}",
    "El archivo construido no tiene el mismo número de objetos": "生成的文件对象数量不同",
    "El archivo construido no tiene los blobs contiguos: {problems}": "生成的文件中数据块不连续：{problems}",
    "La cabecera del archivo construido no conserva versión y campo desconocido": "生成的文件头部未保留版本和未知字段",
    "El objeto {position} cambió de identidad al construir el archivo": "生成文件时，对象 {position} 的标识发生了变化",
    "El objeto {position} no se editó y sus bytes cambiaron": "对象 {position} 未被编辑，但其字节发生了变化",
    "El objeto {position} no contiene el árbol editado": "对象 {position} 不包含编辑后的树",
    "El objeto editado {position} no se recodifica igual": "编辑后的对象 {position} 重新编码后不一致",
    "El objeto editado {position} no decodifica: {error}": "编辑后的对象 {position} 无法解码：{error}",
    "El objeto editado {position} tiene la cadena «{text}» con un hash que no le corresponde ({hash:016X}; debería ser {expected:016X})":
        "编辑后的对象 {position} 中的字符串“{text}”的哈希与之不符（{hash:016X}；应为 {expected:016X}）",
    "La tabla de cadenas cambió al construir el archivo": "生成文件时字符串表发生了变化",
    "La tabla de cadenas tiene «{text}» con un hash que no le corresponde ({hash:016X})":
        "字符串表中“{text}”的哈希与之不符（{hash:016X}）",
    "El script editado {position} no se recodifica igual": "编辑后的脚本 {position} 重新编码后不一致",
    "En el script editado {position} cambió algo más que literales y valores":
        "编辑后的脚本 {position} 中，除字面量和值以外还有其他内容发生了变化",
    "El script editado {position} no se puede volver a leer: {error}": "编辑后的脚本 {position} 无法重新读取：{error}",
    "{name} es de solo lectura. Quítale ese atributo o usa «Guardar como».": "{name} 是只读的。请取消该属性，或使用“另存为”。",
    "No hay permiso para escribir en {folder}. Si el juego sigue abierto, ciérralo; si no, ejecuta la herramienta con permisos suficientes o guarda en otra carpeta.":
        "没有写入 {folder} 的权限。如果游戏仍在运行，请将其关闭；否则，请以足够的权限运行本工具，或保存到其他文件夹。",
    "No queda espacio en el disco de {folder}.": "{folder} 所在的磁盘空间不足。",
    "No se pudo escribir {path}: {error}": "无法写入 {path}：{error}",
    "{path} es una carpeta": "{path} 是文件夹",
    "No existe la carpeta {folder}": "文件夹 {folder} 不存在",
    "{name} apareció mientras se creaba; no se sobrescribe": "{name} 在创建过程中已出现，因此不会覆盖它",
    "La copia {copy} no coincide con el archivo copiado; no se guarda nada": "副本 {copy} 与被复制的文件不一致；不会保存任何内容",
    "No se pudo marcar {copy} como solo lectura: {error}": "无法将 {copy} 设为只读：{error}",
    "Aviso: {name} ya venía modificado (no es el original de Steam); la copia lo conserva tal cual.":
        "警告：{name} 此前已被修改（不是 Steam 原版）；备份会原样保留它。",
    "No se guarda nunca encima de {name}: es la copia del original. Usa «Guardar como».":
        "永远不会保存到 {name} 上：它是原始备份。请使用“另存为”。",
    "No se pudo guardar la copia rotativa: {error}": "无法保存轮换备份：{error}",
    "Se escribió {name} pero no se pudo releer: {error}": "已写入 {name}，但无法重新读取：{error}",
    "{name} no coincide con lo que se quería escribir. Restaura el original desde Archivo → Restaurar original.":
        "{name} 与要写入的内容不一致。请通过“文件 → 恢复原始备份”恢复原始文件。",
    "Ese archivo ya es la copia del original": "该文件已经是原始备份",
    "No existe {copy} junto a {name}: no hay copia del original que restaurar":
        "{name} 旁边没有 {copy}：没有可恢复的原始备份",
    "No se pudo leer {copy}: {error}": "无法读取 {copy}：{error}",
    "{copy} no es un OBSP válido: {error}": "{copy} 不是有效的 OBSP：{error}",
    "{name} no quedó idéntico a {copy} tras restaurar": "恢复后，{name} 与 {copy} 不完全相同",
    "El documento no tiene ruta: indica dónde guardarlo": "文档没有路径：请指定保存位置",
})

# patches.py: crear y aplicar parches
_merge(MESSAGES, {
    ("operación", "valor"): "值",
    ("operación", "quitar"): "移除",
    ("operación", "mover"): "移动",
    ("operación", "insertar"): "插入",
    ("operación", "nulo"): "空值",
    ("operación", "copiar"): "复制",
    ("operación", "referencia"): "引用",
    "Un {kind} no es una hoja editable": "{kind} 不是可编辑的叶节点",
    "Valor mal formado en el parche": "补丁中的值格式错误",
    "Un número ocupa 4 bytes": "数字占 4 字节",
    "Un bool ocupa un byte": "bool 占 1 字节",
    "Valor mal formado en el parche: {error}": "补丁中的值格式错误：{error}",
    "no hay en el original ningún {value} del que copiar": "原始文件中没有可供复制的 {value}",
    "cambió la clase del objeto raíz": "根对象的类发生了变化",
    "no se puede expresar el cambio de {old} a {new}": "无法表示从 {old} 到 {new} 的更改",
    "no hay en el original nada de lo que copiar {value}": "原始文件中没有可复制出 {value} 的内容",
    "La base no tiene los mismos objetos, en el mismo orden, que el archivo actual":
        "基准文件与当前文件的对象或其顺序不一致",
    "{object}: en un script solo puede haber cambios de valor": "{object}：脚本中只能有值的更改",
    "El parche no reproduce el archivo actual al reaplicarlo sobre la base; no se escribe":
        "在基准文件上重新应用补丁时无法得到当前文件；不会写入补丁",
    "objeto de origen": "源对象",
    "objeto": "对象",
    "Un {kind} del parche está mal formado": "补丁中的{kind}格式错误",
    "El {kind} {path} ({identity}) no existe en este archivo": "此文件中不存在{kind} {path}（{identity}）",
    "El {kind} {identity} se llama {actual}, no {path}": "{kind} {identity} 的名称是 {actual}，而不是 {path}",
    "Ruta mal formada en el parche": "补丁中的路径格式错误",
    "{where}: la ruta {path} no existe": "{where}：路径 {path} 不存在",
    "No es un parche de D2ScriptViewer": "不是 D2ScriptViewer 补丁",
    "Versión de parche {version} no admitida (se admite la {supported})": "不支持补丁版本 {version}（支持的版本为 {supported}）",
    "El parche no tiene la lista de objetos": "补丁中没有对象列表",
    "{object}: el original no coincide con el del parche": "{object}：原始内容与补丁中的不一致",
    "{object} tiene cambios sin guardar: deshazlos o guárdalos antes de aplicar el parche":
        "{object} 有未保存的更改：请在应用补丁前撤销或保存这些更改",
    "{object} no es el que espera el parche (su contenido es otro)": "{object} 不是补丁所期望的对象（其内容不同）",
    "{object}: faltan las operaciones": "{object}：缺少操作",
    "{where}: origen de copia mal formado": "{where}：复制源格式错误",
    "{where}: el objeto de origen no está entre las fuentes del parche": "{where}：源对象不在补丁的来源中",
    "{where}: operación mal formada": "{where}：操作格式错误",
    "{where}: en un script solo se aplican cambios de valor": "{where}：脚本中只能应用值的更改",
    "{where}: en esa ruta está {label}": "{where}：该路径上是 {label}",
    "{where}: el valor es de tipo {type}": "{where}：值的类型是 {type}",
    "{where}: el valor actual ({value}) no es el que espera el parche": "{where}：当前值（{value}）不是补丁所期望的值",
    "{where}: la referencia {identity} no existe": "{where}：引用 {identity} 不存在",
    "{where}: {path} no es una lista ni un mapa": "{where}：{path} 既不是列表也不是映射",
    "{where}: no hay elemento {index}": "{where}：没有元素 {index}",
    "{where}[{index}] no es el elemento que el parche quita": "{where}[{index}] 不是补丁要移除的元素",
    "{where}: movimiento fuera de la lista": "{where}：移动超出了列表范围",
    "{where}: no se puede insertar en {index}": "{where}：无法在 {index} 处插入",
    "{where}: lo que se copia no es lo que espera el parche": "{where}：复制的内容不是补丁所期望的",
    "{where}: no se sustituye la raíz": "{where}：不能替换根节点",
    "{where}: ahí no está lo que espera el parche": "{where}：该位置不是补丁所期望的内容",
    "{where}: solo un objeto o una referencia pueden pasar a nulo": "{where}：只有对象或引用可以设为空值",
    "{where}: referencia mal formada": "{where}：引用格式错误",
    "{where}: operación desconocida {kind!r}": "{where}：未知的操作 {kind!r}",
    "{where}: el resultado no es el que espera el parche": "{where}：结果不是补丁所期望的",
    "sin cambios": "无更改",
    "{objects}, {operations} ({detail})": "{objects}，{operations}（{detail}）",
    "No se pudo leer {path}: {error}": "无法读取 {path}：{error}",
    "{name} no es un JSON válido: {error}": "{name} 不是有效的 JSON：{error}",
    "{name} no es un parche de D2ScriptViewer": "{name} 不是 D2ScriptViewer 补丁",
})
_merge(PLURALS, {
    ("{count:,} objeto", "{count:,} objetos"): ("{count:,} 个对象",) * 2,
    ("{count:,} operación", "{count:,} operaciones"): ("{count:,} 项操作",) * 2,
})

# export.py: exportación JSON y CSV
_merge(MESSAGES, {
    "No se sabe exportar un {kind}": "不知道如何导出 {kind}",
    "{path} no tiene la forma de una FloatTable": "{path} 不符合 FloatTable 的结构",
    "No se exporta dentro de la carpeta del juego: elige otra carpeta": "不会导出到游戏文件夹中：请选择其他文件夹",
    "{folder} no es una carpeta": "{folder} 不是文件夹",
    "{folder} no está vacía ni contiene una exportación anterior de D2ScriptViewer: elige una carpeta vacía":
        "{folder} 不是空文件夹，也不包含 D2ScriptViewer 之前的导出内容：请选择一个空文件夹",
    "Exportados {objects} y {tables} en {folder} ({size:.1f} MB)": "已将 {objects}和 {tables}导出到 {folder}（{size:.1f} MB）",
    "Exportación cancelada": "导出已取消",
})
_merge(PLURALS, {
    ("{count:,} tabla CSV", "{count:,} tablas CSV"): ("{count:,} 张 CSV 表",) * 2,
})

# gui/app.py: ventana principal
_merge(MESSAGES, {
    "Este archivo es la copia del original: guarda los cambios con «Guardar como».": "此文件是原始备份：请用“另存为”保存更改。",
    "Abrir scripts.obsp": "打开 scripts.obsp",
    "Scripts de Darksiders II": "Darksiders II 脚本",
    "Todos los archivos": "所有文件",
    "Abriendo {name}…": "正在打开 {name}…",
    "No se pudo abrir el archivo": "无法打开文件",
    "Se borró {name}, resto de un guardado interrumpido": "已删除 {name}（中断的保存留下的文件）",
    "No se pudo indexar: {error}": "无法建立索引：{error}",
    "Índice listo: {references:,} referencias, {strings:,} cadenas conocidas":
        "索引已就绪：{references:,} 个引用，{strings:,} 个已知字符串",
    "(no existe) {identity}": "（不存在）{identity}",
    "La referencia {identity} no apunta a ningún objeto de este archivo": "引用 {identity} 未指向此文件中的任何对象",
    "Decodificando {size}…": "正在解码 {size}…",
    "No se pudo decodificar: {error}": "无法解码：{error}",
    "Este objeto no se pudo decodificar: no tiene propiedades a las que ir": "无法解码此对象：没有可转到的属性",
    "Este objeto no se pudo decodificar: {error}": "无法解码此对象：{error}",
    "Script": "脚本",
    "Editables": "可编辑",
    "BOD": "BOD",
    "versión {version}, campo desconocido {flags}": "版本 {version}，未知字段 {flags}",
    "Nombres internos": "内部名称",
    "{count:,} al abrir (máx. {length} caracteres)": "打开时为 {count:,} 个（最长 {length} 个字符）",
    "Estado": "状态",
    "sin cambios": "无更改",
    "No hay ningún objeto seleccionado": "未选择任何对象",
    "¿Aplicar el cambio de todos modos?": "仍要应用此更改吗？",
    "Ese objeto no tiene cambios": "该对象没有更改",
    "Selecciona antes una propiedad en el panel central": "请先在中间面板中选择一个属性",
    "Esa operación no se puede hacer sobre la propiedad seleccionada": "无法对所选属性执行该操作",
    "El elemento ya está en ese extremo de la lista": "该元素已在列表的那一端",
    "La copia repite la clave de la entrada original: cámbiala antes de guardar (una clave repetida impide guardar).":
        "副本与原条目的键重复：请在保存前修改它（键重复会导致无法保存）。",
    "Espera a que termine el índice del archivo para rellenar nulos": "请等待文件索引完成后再填充空值",
    "En el archivo no aparece ningún objeto ni referencia en el hueco {slot}, así que no hay de dónde copiar uno con seguridad.":
        "文件中没有任何对象或引用出现在槽位 {slot} 中，因此无法安全地从别处复制一个。",
    "{changes} sin guardar en {objects}": "{objects}中有 {changes}未保存",
    "Sin cambios": "无更改",
    "{name} es la copia del original y nunca se sobrescribe.\n\nUsa «Guardar como» para guardar los cambios en otro archivo.":
        "{name} 是原始备份，永远不会被覆盖。\n\n请使用“另存为”将更改保存到其他文件。",
    "No hay cambios que guardar": "没有需要保存的更改",
    "Guardar como": "另存为",
    "No se guardó": "未保存",
    "¿Restaurar ahora la copia del original?": "现在恢复原始备份吗？",
    "Este archivo ya es la copia del original.": "此文件已经是原始备份。",
    "No existe {copy} junto a {name}.\n\nLa copia se crea la primera vez que se guarda encima del archivo.":
        "{name} 旁边没有 {copy}。\n\n原始备份会在第一次覆盖保存该文件时创建。",
    "Se copiará {copy} encima de {name} y se verificará.\n• {copy} se conserva.\n• La versión actual irá a {folder} si las copias rotativas están activas.{lost}\n\n¿Restaurar?":
        "将用 {copy} 覆盖 {name} 并进行校验。\n• {copy} 会被保留。\n"
        "• 如果启用了轮换备份，当前版本将移至 {folder}。{lost}\n\n要恢复吗？",
    "Restaurando {name}…": "正在恢复 {name}…",
    "No se restauró": "未恢复",
    "No se restauró el original.\n\n{message}": "未恢复原始文件。\n\n{message}",
    "{name} vuelve a ser el original de Steam.\nSHA-256 {sha}": "{name} 已恢复为 Steam 原版。\nSHA-256 {sha}",
    "{name} vuelve a ser la copia del original.\nSHA-256 {sha}": "{name} 已恢复为原始备份。\nSHA-256 {sha}",
    "Exportar a JSON y CSV (carpeta vacía)": "导出为 JSON 和 CSV（空文件夹）",
    "Exportando a {folder}…": "正在导出到 {folder}…",
    "No se exportó": "未导出",
    "No se exportó.\n\n{message}": "未导出任何内容。\n\n{message}",
    "No se pudo leer el original: {error}": "无法读取原始文件：{error}",
    "No hay diferencias con la base ({base}): no hay nada que poner en un parche.":
        "与基准文件（{base}）没有差异：没有可放入补丁的内容。",
    "Exportar parche": "导出补丁",
    "Parches de D2ScriptViewer": "D2ScriptViewer 补丁",
    "Creando el parche y comprobándolo sobre la base…": "正在创建补丁并在基准文件上验证…",
    "No se creó el parche": "未创建补丁",
    "No se creó el parche.\n\n{message}": "未创建补丁。\n\n{message}",
    "original de Steam": "Steam 原版",
    "no es el original de Steam": "不是 Steam 原版",
    "Parche guardado en {name}": "补丁已保存到 {name}",
    "Parche guardado en {path}.\n\n• {summary}.\n• Base: {base} ({steam}).\n• Comprobado: reaplicado sobre la base da exactamente el archivo actual.":
        "补丁已保存到 {path}。\n\n• {summary}。\n• 基准文件：{base}（{steam}）。\n"
        "• 已验证：在基准文件上重新应用，结果与当前文件完全一致。",
    "Aplicar parche": "应用补丁",
    "No se aplicó el parche.\n\n{message}": "未应用补丁。\n\n{message}",
    "El parche no tiene cambios.": "补丁中没有更改。",
    "Parche aplicado: {summary}.\n\nSon cambios pendientes: revísalos con Ctrl+P, deshazlos todos con Ctrl+Z o guárdalos con Ctrl+S.":
        "已应用补丁：{summary}。\n\n这些是待保存的更改：按 Ctrl+P 查看，按 Ctrl+Z 全部撤销，或按 Ctrl+S 保存。",
    "Abre antes un scripts.obsp con Archivo → Abrir (Ctrl+O)": "请先通过“文件 → 打开”（Ctrl+O）打开 scripts.obsp",
    "Selecciona antes un objeto, o escribe el objeto delante: objeto · propiedad":
        "请先选择一个对象，或在前面写上对象：对象 · 属性",
})
_merge(PLURALS, {
    ("{count:,} objeto no decodifica", "{count:,} objetos no decodifican"): ("{count:,} 个对象无法解码",) * 2,
    ("{count:,} miembro", "{count:,} miembros"): ("{count:,} 个成员",) * 2,
    ("{count:,} valor inicial", "{count:,} valores iniciales"): ("{count:,} 个初始值",) * 2,
    ("{count:,} función", "{count:,} funciones"): ("{count:,} 个函数",) * 2,
    ("{count:,} estado", "{count:,} estados"): ("{count:,} 个状态",) * 2,
    ("{count:,} literal o valor", "{count:,} literales o valores"): ("{count:,} 个字面量或值",) * 2,
    ("modificado: {count:,} propiedad, {size:,} bytes al guardar", "modificado: {count:,} propiedades, {size:,} bytes al guardar"):
        ("已修改：{count:,} 个属性，保存后为 {size:,} 字节",) * 2,
    ("{count:,} cambio", "{count:,} cambios"): ("{count:,} 处更改",) * 2,
    ("• Se perderá {count:,} cambio sin guardar.", "• Se perderán {count:,} cambios sin guardar."):
        ("• 将丢失 {count:,} 处未保存的更改。",) * 2,
})

# gui/details.py, script_view.py y pending_view.py
_merge(MESSAGES, {
    "DETALLES": "详细信息",
    "Detalles": "详细信息",
    "Hex": "十六进制",
    "Apunta a": "指向",
    "Usado por": "被引用",
    "Propiedad": "属性",
    "Objeto": "对象",
    "Referencias": "引用",
    "Ruta": "路径",
    "Nombre": "名称",
    "Clase": "类",
    "Carpeta": "文件夹",
    "Identidad": "标识",
    "Grupo": "组",
    "Tipo": "类型",
    "Offset": "偏移量",
    "0x{offset:X} ({offset:,})": "0x{offset:X}（{offset:,}）",
    "Tamaño": "大小",
    "{size:,} bytes": "{size:,} 字节",
    "Posición en el índice": "索引位置",
    "{position:,}": "{position:,}",
    "No se pudo leer la cabecera: {error}": "无法读取头部：{error}",
    "Este objeto no es un script compilado.": "此对象不是已编译脚本。",
    "{size:,} bytes · offsets absolutos en el archivo · versión editada (aún sin guardar)":
        "{size:,} 字节 · 文件中的绝对偏移量 · 编辑后的版本（尚未保存）",
    "{size:,} bytes · offsets absolutos en el archivo": "{size:,} 字节 · 文件中的绝对偏移量",
    "{title} (indexando…)": "{title}（正在建立索引…）",
    "Apunta a ({count:,})": "指向（{count:,}）",
    "Usado por ({count:,})": "被引用（{count:,}）",
    "Selecciona un script (tipo 0).": "请选择一个脚本（类型 0）。",
    "Hash": "哈希",
    "Símbolo": "符号",
    "Versión {version} · {symbols:,} símbolos · cuerpo de {size:,} bytes a partir de 0x{offset:X}. Los miembros y el código desensamblado están en el panel central.":
        "版本 {version} · {symbols:,} 个符号 · 从 0x{offset:X} 开始的 {size:,} 字节主体。成员和反汇编代码位于中间面板。",
    "Cambios pendientes — D2ScriptViewer": "待保存的更改 — D2ScriptViewer",
    "Cambio": "更改",
    "Antes": "更改前",
    "Después": "更改后",
    "Cerrar": "关闭",
    "Ir": "转到",
    "{changes} en {objects}": "{objects}中有 {changes}",
    "No hay cambios pendientes.": "没有待保存的更改。",
})

# gui/editors.py y search_view.py: diálogos y búsqueda global
_merge(MESSAGES, {
    "Cambiar referencia — D2ScriptViewer": "更改引用 — D2ScriptViewer",
    "Ahora es nulo: elige el objeto al que apuntará la referencia nueva.": "当前为空值：请选择新引用要指向的对象。",
    "(no existe)": "（不存在）",
    "Ahora apunta a: {target}  [{identity}]": "当前指向：{target}  [{identity}]",
    "Filtrar": "筛选",
    "Cancelar": "取消",
    "Aceptar": "确定",
    "(se muestran {limit:,}; afina el filtro)": "（显示 {limit:,} 个；请缩小筛选范围）",
    "Rellenar nulo — D2ScriptViewer": "填充空值 — D2ScriptViewer",
    "valor del campo": "字段的值",
    "elemento de la lista": "列表元素",
    "valor de un par": "键值对的值",
    "Hueco: {slot} ({role}). Se copia un objeto de una clase que ya aparece en este mismo hueco en el archivo; elige un ejemplo y se insertará una copia exacta.":
        "槽位：{slot}（{role}）。将复制一个对象，其类已在文件中的同一槽位出现过；选择一个示例，即可插入它的精确副本。",
    "Clase / ejemplo": "类 / 示例",
    "{name}  ({count:,} en el archivo)": "{name}（文件中有 {count:,} 个）",
    "En el archivo no hay objetos en este hueco.": "文件中此槽位没有对象。",
    "Copiar este objeto": "复制此对象",
    "Referencia a un objeto…": "引用一个对象…",
    "Buscar — D2ScriptViewer": "查找 — D2ScriptViewer",
    "Escribe un texto o un número y pulsa Intro.": "输入文本或数字，然后按 Enter。",
    "Rutas, nombres, carpetas y clases": "路径、名称、文件夹和类",
    "Valores y símbolos": "值和符号",
    "Nombres de campo": "字段名",
    "Dónde": "位置",
    "Coincidencia": "匹配项",
    "Buscando «{text}»…": "正在查找“{text}”…",
    "(búsqueda cancelada)": "（查找已取消）",
    "(límite alcanzado; afina la búsqueda)": "（已达上限；请缩小查找范围）",
    "{results}. Doble clic para ir al objeto.": "{results}。双击可转到对象。",
    "Error: {error}": "错误：{error}",
})
_merge(PLURALS, {
    ("En este hueco hay {count:,} referencia en el archivo.", "En este hueco hay {count:,} referencias en el archivo."):
        ("文件中此槽位有 {count:,} 个引用。",) * 2,
    ("{count:,} resultado…", "{count:,} resultados…"): ("{count:,} 个结果…",) * 2,
    ("{count:,} resultado", "{count:,} resultados"): ("{count:,} 个结果",) * 2,
})

# gui/object_tree.py y property_view.py
_merge(MESSAGES, {
    "OBJETOS": "对象",
    "Agrupar": "分组方式",
    "(raíz)": "(根)",
    "(sin carpeta)": "（无文件夹）",
    "{visible:,} de {total:,}": "{visible:,} / {total:,}",
    "PROPIEDADES": "属性",
    "Valor": "值",
    "Ir a": "转到",
    "Script compilado: doble clic o F2 edita los literales int, float y bool y los valores de esos tipos; lo demás es de solo lectura":
        "已编译脚本：双击或按 F2 可编辑 int、float 和 bool 字面量及这些类型的值；其余内容只读",
    "Doble clic o F2 para editar un valor · clic derecho para más opciones": "双击或按 F2 编辑值 · 右键单击查看更多选项",
    "Sin resultados": "无结果",
    "{rank:,} de {total:,}": "{rank:,} / {total:,}",
    "Ctrl+D duplica, Supr elimina, Alt+↑/↓ mueve": "Ctrl+D 创建副本，Del 删除，Alt+↑/↓ 移动",
    "clic derecho: poner a nulo": "右键单击：设为空值",
    "clic derecho: rellenar con un objeto": "右键单击：用对象填充",
    "Doble clic o Intro para ir al destino · F2 para cambiar la referencia": "双击或按 Enter 转到目标 · 按 F2 更改引用",
    "F2 o doble clic para cambiar la cadena: sugiere las del archivo y admite nuevas (distingue mayúsculas)":
        "按 F2 或双击更改字符串：会提示文件中已有的字符串，也可输入新字符串（区分大小写）",
    "Solo lectura: en los scripts solo se editan los literales int, float y bool y los valores de esos tipos, sin cambiar tamaños":
        "只读：脚本中只能编辑 int、float 和 bool 字面量及这些类型的值，且不能改变大小",
    "Doble clic o F2 para editar": "双击或按 F2 编辑",
    "Las tuplas tienen tamaño fijo en el juego: solo se editan sus valores": "元组在游戏中大小固定：只能编辑其中的值",
    "Este valor no se edita escribiendo: usa el clic derecho para las operaciones de estructura":
        "此值不能通过输入编辑：请右键单击使用结构操作",
    "Ir al destino": "转到目标",
    "Cambiar referencia…": "更改引用…",
    "Revertir esta propiedad": "还原此属性",
    "Copiar valor": "复制值",
    "Copiar ruta de la propiedad": "复制属性路径",
    "Copiar ruta completa": "复制完整路径",
    "Rellenar con un objeto…": "用对象填充…",
})

# patches.py (cont.)
_merge(MESSAGES, {
    "la lista cambió demasiado para describirla elemento a elemento": "列表变化太大，无法逐个元素描述",
})

# patches.py (base)
_merge(MESSAGES, {
    "archivo abierto": "已打开的文件",
})

# gui/app.py (nombre del parche)
_merge(MESSAGES, {
    "cambios": "更改",
})

# i18n.py y patches.py (fase 13): el separador de una enumeración y el detalle del resumen de un parche
_merge(MESSAGES, {
    ("separador", ", "): "、",
    "{count} {kind}": "{kind} {count} 项",
})
