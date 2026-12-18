# SPDX-FileCopyrightText: 2026 BOTProT800
# SPDX-License-Identifier: MIT

"""Idioma de la interfaz (fases 12 y 13): catálogos, plantillas, idioma inicial, vocabulario y rutas."""

from __future__ import annotations

import ast
import json
import os
import re
import string
import sys
import unittest
from pathlib import Path
from unittest import mock

import d2scriptviewer
from d2scriptviewer import i18n, i18n_en, i18n_zh_hans, settings, vocabulary
from d2scriptviewer.document import Document
from d2scriptviewer.formats import bod, script
from tests import fixtures
from tests.support import TempDirMixin, real_bytes, requires_real_file

PACKAGE = Path(d2scriptviewer.__file__).parent
#: Lo que no puede salir en una traducción.
SPANISH_MARKS = re.compile(r"[áéíóúÁÉÍÓÚñÑüÜ¿¡«»]")
#: Los catálogos de la interfaz.
CATALOGS = (i18n_en, i18n_zh_hans)
#: Módulos que definen las funciones de traducción y las llaman con textos variables. De
#: ``i18n.py`` solo se recogen las llamadas con textos literales (el separador de :func:`.i18n.join`).
DYNAMIC = {"i18n.py", "i18n_en.py", "i18n_zh_hans.py"}


def _function_name(call: ast.Call) -> str | None:
    func = call.func
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name) and func.value.id == "i18n":
        return func.attr
    return None


def _literal(node: ast.AST | None) -> str | None:
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def _keyword(call: ast.Call, name: str) -> ast.AST | None:
    return next((keyword.value for keyword in call.keywords if keyword.arg == name), None)


def collect_messages() -> tuple[dict[object, str], dict[tuple[str, str], str], list[str]]:
    """(textos, plurales, problemas) de todas las llamadas de traducción del paquete."""
    messages: dict[object, str] = {}
    plurals: dict[tuple[str, str], str] = {}
    problems: list[str] = []
    for path in sorted(PACKAGE.rglob("*.py")):
        if path.name in DYNAMIC - {"i18n.py"}:
            continue
        where = path.relative_to(PACKAGE).as_posix()
        tree = ast.parse(path.read_text(encoding="utf-8"))
        found = problems if path.name not in DYNAMIC else []
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id == "_" and isinstance(node.ctx, ast.Store):
                found.append(f"{where}:{node.lineno}: se asigna a «_», que es la función de traducción")
            if not isinstance(node, ast.Call):
                continue
            name = _function_name(node)
            place = f"{where}:{node.lineno}"
            if name == "_":
                text = _literal(node.args[0]) if len(node.args) == 1 and not node.keywords else None
                if text is None:
                    found.append(f"{place}: _() sin un texto literal")
                else:
                    messages.setdefault(text, place)
            elif name == "N_":
                text = _literal(node.args[0]) if node.args else None
                context_node = node.args[1] if len(node.args) > 1 else _keyword(node, "context")
                context = _literal(context_node)
                if text is None or (context_node is not None and context is None):
                    found.append(f"{place}: N_() sin textos literales")
                else:
                    messages.setdefault(text if context is None else (context, text), place)
            elif name == "pgettext":
                context, text = (_literal(arg) for arg in node.args) if len(node.args) == 2 else (None, None)
                if context is None or text is None:
                    found.append(f"{place}: pgettext() sin textos literales")
                else:
                    messages.setdefault((context, text), place)
            elif name == "ngettext":
                singular, plural = (_literal(arg) for arg in node.args[:2]) if len(node.args) == 3 else (None, None)
                if singular is None or plural is None:
                    found.append(f"{place}: ngettext() sin textos literales")
                else:
                    plurals.setdefault((singular, plural), place)
            elif name == "Deferred":
                text = _literal(node.args[0]) if node.args else None
                plural_node, context_node = _keyword(node, "plural"), _keyword(node, "context")
                plural, context = _literal(plural_node), _literal(context_node)
                if text is None or (plural_node is not None and plural is None) or (
                        context_node is not None and context is None):
                    found.append(f"{place}: Deferred() sin textos literales")
                elif plural is not None:
                    plurals.setdefault((text, plural), place)
                else:
                    messages.setdefault(text if context is None else (context, text), place)
    return messages, plurals, problems


def fields(text: str) -> list[tuple[str, str, str | None]]:
    """Los marcadores de una plantilla: (nombre, formato, conversión)."""
    return sorted((name, spec or "", conversion) for _literal_text, name, spec, conversion
                  in string.Formatter().parse(text) if name is not None)


class CatalogTests(unittest.TestCase):
    """Cada texto marcado tiene su traducción en cada catálogo, con los mismos marcadores, y no sobra ninguna."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.messages, cls.plurals, cls.problems = collect_messages()

    def test_calls_use_literal_texts(self) -> None:
        self.assertEqual(self.problems, [])

    def test_every_message_is_translated(self) -> None:
        for catalog in CATALOGS:
            with self.subTest(catalogo=catalog.__name__):
                missing = [f"{where}: {key!r}" for key, where in self.messages.items() if key not in catalog.MESSAGES]
                missing += [f"{where}: {key!r}" for key, where in self.plurals.items() if key not in catalog.PLURALS]
                self.assertEqual(missing, [])

    def test_no_unused_entries(self) -> None:
        for catalog in CATALOGS:
            with self.subTest(catalogo=catalog.__name__):
                self.assertEqual(sorted(map(repr, set(catalog.MESSAGES) - set(self.messages))), [])
                self.assertEqual(sorted(map(repr, set(catalog.PLURALS) - set(self.plurals))), [])

    def test_same_placeholders(self) -> None:
        for catalog in CATALOGS:
            for key, translated in catalog.MESSAGES.items():
                spanish = key[1] if isinstance(key, tuple) else key
                with self.subTest(catalogo=catalog.__name__, texto=spanish):
                    self.assertEqual(fields(translated), fields(spanish))
            for (singular, plural), (translated_singular, translated_plural) in catalog.PLURALS.items():
                with self.subTest(catalogo=catalog.__name__, texto=plural):
                    self.assertEqual(fields(translated_singular), fields(singular))
                    self.assertEqual(fields(translated_plural), fields(plural))

    def test_english_has_no_spanish_marks(self) -> None:
        texts = list(i18n_en.MESSAGES.values()) + [form for forms in i18n_en.PLURALS.values() for form in forms]
        self.assertEqual([text for text in texts if SPANISH_MARKS.search(text)], [])

    def test_vocabulary_is_unambiguous(self) -> None:
        """En cada contexto, dos términos no se traducen igual: :func:`.i18n.canonical` no puede dudar."""
        for catalog in CATALOGS:
            by_context: dict[str, list[str]] = {}
            for key, translated in catalog.MESSAGES.items():
                if isinstance(key, tuple):
                    by_context.setdefault(key[0], []).append(translated)
            for context, values in by_context.items():
                with self.subTest(catalogo=catalog.__name__, contexto=context):
                    self.assertEqual(sorted(value for value in set(values) if values.count(value) > 1), [])


#: Chino: un carácter chino (los ideogramas; la puntuación de ancho completo va aparte).
HAN = re.compile(r"[\u3400-\u9fff]")
#: Puntuación china de ancho completo.
FULL_WIDTH = "，。：；？！（）“”、"
#: Textos chinos con letras latinas y sin ideogramas: teclas, siglas y un número en hexadecimal.
CHINESE_WITHOUT_HAN = {"Ctrl+Shift+S", "Ctrl+Shift+F", "Del", "Alt+←", "Alt+→", "BOD", "0x{offset:X}（{offset:,}）"}


def chinese_typography(text: str) -> list[str]:
    """Las reglas de tipografía del glosario de la fase 13 que se pueden comprobar."""
    problems = []
    plain = re.sub(r"\{[^{}]*\}", "\x00", text).replace(" · ", "\x00")
    if re.search(r"[\u3400-\u9fff][,;:?!.]|[,;:?!][\u3400-\u9fff]", plain):
        problems.append("puntuación ASCII junto a un carácter chino")
    if re.search(r"[\u3400-\u9fff][A-Za-z0-9]|[A-Za-z0-9][\u3400-\u9fff]", plain):
        problems.append("falta el espacio entre un carácter chino y uno latino")
    if re.search(rf"[ ][{FULL_WIDTH}]|[{FULL_WIDTH}][ ]", plain):
        problems.append("espacio junto a la puntuación china")
    if "«" in text or "»" in text:
        problems.append("comillas «»")
    return problems


class ChineseCatalogTests(unittest.TestCase):
    """El catálogo chino sigue el glosario y la tipografía aprobados el 2026-12-16 (criterio 3 de la fase 13)."""

    def texts(self) -> list[str]:
        return list(i18n_zh_hans.MESSAGES.values()) + [form for forms in i18n_zh_hans.PLURALS.values() for form in forms]

    def test_no_spanish_marks(self) -> None:
        self.assertEqual([text for text in self.texts() if SPANISH_MARKS.search(text)], [])

    def test_every_text_is_chinese(self) -> None:
        """Un texto con letras latinas fuera de los marcadores lleva también ideogramas: no se quedó sin traducir."""

        def untranslated(text: str) -> bool:
            literal = re.sub(r"\{[^{}]*\}", "", text)
            return bool(re.search("[A-Za-z]", literal)) and not HAN.search(literal)

        self.assertEqual([text for text in self.texts() if untranslated(text) and text not in CHINESE_WITHOUT_HAN], [])
        self.assertEqual(sorted(CHINESE_WITHOUT_HAN - set(self.texts())), [])  # la lista no lleva restos

    def test_typography(self) -> None:
        found = [f"{problem}: {text!r}" for text in self.texts() for problem in chinese_typography(text)]
        self.assertEqual(found, [])

    def test_plurals_have_one_form(self) -> None:
        self.assertEqual([key for key, (singular, plural) in i18n_zh_hans.PLURALS.items() if singular != plural], [])

    def test_root_keeps_ascii_parentheses(self) -> None:
        """Ctrl+G reconoce la raíz por «(» (``bod.parse_path_label``)."""
        self.assertEqual(i18n_zh_hans.MESSAGES[("ruta", "(raíz)")], "(根)")

    def test_glossary_terms(self) -> None:
        """Una muestra del glosario aprobado: si se cambia un término, se cambia en todas partes."""
        messages = i18n_zh_hans.MESSAGES
        self.assertEqual(messages[("tipo", "objeto")], "对象")
        self.assertEqual(messages[("tipo", "referencia")], "引用")
        self.assertEqual(messages["Restaurar original…"], "恢复原始备份…")
        self.assertEqual(messages["Duplicar elemento"], "创建元素副本")
        self.assertEqual(messages["Copiar valor"], "复制值")
        for key, text in messages.items():
            spanish = key[1] if isinstance(key, tuple) else key
            if "copia del original" in spanish.lower():
                with self.subTest(texto=spanish):
                    self.assertIn("原始备份", text)


#: Módulos que solo usa la CLI (sigue en español) o que definen la traducción.
CLI_ONLY = {"cli.py", "verification.py", "selftest.py", "wording.py", "__main__.py", *DYNAMIC}
#: Funciones que solo usa la CLI.
CLI_FUNCTIONS = {("formats/script.py", "disassembly_lines")}
#: Literales canónicos con marcas del español: identificadores, claves del JSON y entradas que se aceptan.
CANONICAL = {
    ("diffing.py", "añadido"),  # clase de cambio (diffing.KINDS)
    ("search.py", "símbolo"),  # dónde coincide un resultado (search.WHERE)
    ("vocabulary.py", "categoría"),  # contexto de pgettext
    ("document.py", "«"), ("document.py", "»"),  # comillas que Ctrl+G quita alrededor de una ruta
    ("edits.py", "sí"),  # «sí» vale como true al editar un bool
    ("export.py", "tamaño"), ("patches.py", "tamaño"),  # claves del JSON
}
SPANISH_WORDS = re.compile(r"\b(el|la|los|las|del|una|unos|que|para|sin|hay|está|son|con|por|como|antes|ningún|"
                           r"ninguna|todavía|aquí|archivo|objeto|objetos|ruta|propiedad|cambios|copia|guardar)\b",
                           re.IGNORECASE)
TRANSLATING = {"_", "N_", "ngettext", "pgettext", "Deferred", "term"}


def untranslated_literals() -> list[str]:
    """Literales con aspecto de texto en español fuera de las funciones de traducción y de los docstrings."""
    found = []
    for path in sorted(PACKAGE.rglob("*.py")):
        where = path.relative_to(PACKAGE).as_posix()
        if path.name in CLI_ONLY:
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        skipped: set[int] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
                skipped.add(id(node.value))  # docstrings y comentarios de atributo
            inside_translation = isinstance(node, ast.Call) and (_function_name(node) in TRANSLATING or (
                isinstance(node.func, ast.Name) and node.func.id in TRANSLATING))
            cli_function = isinstance(node, ast.FunctionDef) and (where, node.name) in CLI_FUNCTIONS
            if inside_translation or cli_function:
                skipped.update(id(sub) for sub in ast.walk(node))
        for node in ast.walk(tree):
            if not isinstance(node, ast.Constant) or not isinstance(node.value, str) or id(node) in skipped:
                continue
            text = node.value
            if (where, text) in CANONICAL:
                continue
            if SPANISH_MARKS.search(text) or (" " in text.strip() and SPANISH_WORDS.search(text)):
                found.append(f"{where}:{node.lineno}: {text!r}")
    return found


class ResidueTests(unittest.TestCase):
    def test_no_untranslated_literals(self) -> None:
        """Ningún texto en español de los módulos que llegan a la GUI se queda fuera del catálogo."""
        self.assertEqual(untranslated_literals(), [])

    def test_catalog_has_no_repeated_keys(self) -> None:
        """Una clave repetida en el mismo diccionario se pisaría sin avisar."""
        repeated = []
        for name in ("i18n_en.py", "i18n_zh_hans.py"):
            tree = ast.parse((PACKAGE / name).read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Dict):
                    keys = [ast.literal_eval(key) for key in node.keys if key is not None]
                    repeated += [(name, key) for index, key in enumerate(keys) if key in keys[:index]]
        self.assertEqual(repeated, [])


class TemplateTests(unittest.TestCase):
    def tearDown(self) -> None:
        i18n.reset()

    def test_cli_default_is_spanish_with_python_grouping(self) -> None:
        i18n.reset()
        self.assertEqual(i18n.language(), i18n.SPANISH)
        self.assertEqual(i18n._("Guardar"), "Guardar")
        self.assertEqual(i18n._("… y {count:,} más").format(count=7862), "… y 7,862 más")

    def test_interface_grouping(self) -> None:
        i18n.set_language(i18n.SPANISH)
        self.assertEqual(i18n._("… y {count:,} más").format(count=1145518), "… y 1 145 518 más")
        i18n.set_language(i18n.ENGLISH)
        self.assertEqual(i18n._("… y {count:,} más").format(count=1145518), "… and 1,145,518 more")
        self.assertEqual(i18n._("Guardar"), "Save")
        i18n.set_language(i18n.CHINESE)
        self.assertEqual(i18n._("… y {count:,} más").format(count=1145518), "… 还有 1,145,518 项")
        self.assertEqual(i18n._("Guardar"), "保存")

    def test_plurals(self) -> None:
        for code, one, many in ((i18n.SPANISH, "1 elemento", "1 200 elementos"), (i18n.ENGLISH, "1 item", "1,200 items"),
                                (i18n.CHINESE, "1 个元素", "1,200 个元素")):
            i18n.set_language(code)
            with self.subTest(idioma=code):
                self.assertEqual(vocabulary.value_text(bod.BodList(0, [bod.Int32.of(1)])), one)
                self.assertEqual(vocabulary.value_text(bod.BodList(0, [bod.Int32.of(1)] * 1200)), many)

    def test_deferred_is_canonical_and_shows_translated(self) -> None:
        i18n.set_language(i18n.ENGLISH)
        params = i18n.Deferred("{count:,} parámetro", plural="{count:,} parámetros", count=2)
        label = i18n.Deferred("función · {params} · {size:,} bytes", params=params, size=1234)
        self.assertEqual(label, "función · 2 parámetros · 1,234 bytes")
        self.assertEqual(i18n.shown(label), "function · 2 parameters · 1,234 bytes")
        i18n.set_language(i18n.SPANISH)
        self.assertEqual(i18n.shown(label), "función · 2 parámetros · 1 234 bytes")
        self.assertEqual(i18n.shown("texto normal"), "texto normal")

    def test_variants_and_inverse(self) -> None:
        self.assertEqual(i18n.variants("Funciones", "ruta"), ("Funciones", "Functions", "函数"))
        i18n.set_language(i18n.ENGLISH)
        self.assertEqual(i18n.canonical("string", "tipo"), "cadena")
        self.assertEqual(vocabulary.canonical_type("(any)"), "(cualquiera)")
        self.assertEqual(vocabulary.shown_type("cadena"), "string")
        self.assertEqual(vocabulary.shown_type("op_3A"), "op_3A")
        i18n.set_language(i18n.CHINESE)
        self.assertEqual(i18n.canonical("字符串", "tipo"), "cadena")
        self.assertEqual(vocabulary.canonical_type("（任意）"), "(cualquiera)")
        self.assertEqual(vocabulary.shown_type("cadena"), "字符串")

    def test_join(self) -> None:
        """Las enumeraciones llevan el separador del idioma: «、» en chino (fase 13)."""
        for code, expected in ((i18n.SPANISH, "a, b"), (i18n.ENGLISH, "a, b"), (i18n.CHINESE, "a、b")):
            i18n.set_language(code)
            with self.subTest(idioma=code):
                self.assertEqual(i18n.join(["a", "b"]), expected)
        i18n.reset()
        self.assertEqual(i18n.join(iter(["x", "y", "z"])), "x, y, z")  # la CLI


class InitialLanguageTests(unittest.TestCase):
    def test_order(self) -> None:
        """``D2SV_LANG``, luego lo elegido en el menú y, si no hay nada, inglés."""
        with mock.patch.dict(os.environ, {i18n.LANGUAGE_ENV: ""}):
            self.assertEqual(i18n.initial_language(None), i18n.ENGLISH)
            self.assertEqual(i18n.initial_language("es"), i18n.SPANISH)
            self.assertEqual(i18n.initial_language("en"), i18n.ENGLISH)
            self.assertEqual(i18n.initial_language("fr"), i18n.ENGLISH)  # un valor no válido se ignora
            self.assertEqual(i18n.initial_language(3), i18n.ENGLISH)
        with mock.patch.dict(os.environ, {i18n.LANGUAGE_ENV: " EN "}):
            self.assertEqual(i18n.initial_language("es"), i18n.ENGLISH)
        with mock.patch.dict(os.environ, {i18n.LANGUAGE_ENV: "es"}):
            self.assertEqual(i18n.initial_language(None), i18n.SPANISH)
        with mock.patch.dict(os.environ, {i18n.LANGUAGE_ENV: ""}):
            self.assertEqual(i18n.initial_language("zh-hans"), i18n.CHINESE)
            self.assertEqual(i18n.initial_language("zh"), i18n.ENGLISH)  # solo el código completo
        with mock.patch.dict(os.environ, {i18n.LANGUAGE_ENV: " ZH-Hans "}):
            self.assertEqual(i18n.initial_language("es"), i18n.CHINESE)  # sin distinguir mayúsculas

    def test_default_does_not_follow_the_system_language(self) -> None:
        """Decisión del usuario (2026-11-20): sin nada elegido, inglés aunque Windows esté en español."""
        self.assertEqual(i18n.DEFAULT_LANGUAGE, i18n.ENGLISH)
        with mock.patch.dict(os.environ, {i18n.LANGUAGE_ENV: "", "LC_ALL": "es_MX.UTF-8", "LANG": "es_ES.UTF-8"}):
            self.assertEqual(i18n.initial_language(None), i18n.ENGLISH)

    def test_language_is_a_known_setting(self) -> None:
        self.assertIn("language", settings.KNOWN_KEYS)


class SettingsPersistenceTests(TempDirMixin, unittest.TestCase):
    def test_language_round_trip(self) -> None:
        path = self.make_temp_dir() / "config.json"
        settings.save_settings({"language": "en", "otra": 1}, path)
        self.assertEqual(json.loads(path.read_text(encoding="utf-8")), {"language": "en"})
        self.assertEqual(settings.load_settings(path), {"language": "en"})
        settings.save_settings({"language": i18n.CHINESE}, path)
        self.assertEqual(settings.load_settings(path), {"language": "zh-hans"})


class VocabularyTests(unittest.TestCase):
    """Las rutas canónicas no cambian; la interfaz las muestra traducidas y Ctrl+G acepta las dos."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.document = Document.from_bytes(fixtures.make_obsp())

    def tearDown(self) -> None:
        i18n.reset()

    def script_tree(self) -> script.ScriptTree:
        info = next(info for info in self.document.objects if info.is_script)
        tree = self.document.bod(info.position)
        assert isinstance(tree, script.ScriptTree)
        return tree

    def test_script_labels(self) -> None:
        tree = self.script_tree()
        functions = next(index for index, field in enumerate(tree.root.fields) if field.name.text == "Funciones")
        path = (functions, 0, 0)
        self.assertEqual(bod.path_label(tree, path), "Funciones." + tree.root.fields[functions].value.fields[0].name.text
                         + ".Parámetros")
        canonical = vocabulary.path_text(tree, path)
        self.assertEqual(canonical, bod.path_label(tree, path))
        i18n.set_language(i18n.ENGLISH)
        self.assertEqual(vocabulary.path_label(tree, path), canonical.replace("Funciones", "Functions")
                         .replace("Parámetros", "Parameters"))
        self.assertEqual(i18n.text(canonical), vocabulary.path_label(tree, path))
        self.assertEqual(vocabulary.path_label(tree, ()), "(root)")

    def test_round_trip_in_every_language(self) -> None:
        """Cada fila de los fixtures: la ruta que se ve, en cada idioma, lleva a la misma fila."""
        for code in i18n.LANGUAGES:
            i18n.set_language(code)
            for info in self.document.objects:
                tree = self.document.bod(info.position)
                for path, _node in bod.walk(tree.root):
                    if not path:
                        continue
                    for text in (vocabulary.path_label(tree, path), bod.path_label(tree, path)):
                        with self.subTest(idioma=code, ruta=text):
                            steps = bod.parse_path_label(text)
                            self.assertEqual(bod.find_path(tree, steps, vocabulary.NAMES).path, path)

    def test_english_terms_and_messages(self) -> None:
        i18n.set_language(i18n.ENGLISH)
        tree = self.script_tree()
        for text in ("Functions", "functions", "FUNCIONES", "Funciones"):
            with self.subTest(texto=text):
                match = bod.find_path(tree, bod.parse_path_label(text), vocabulary.NAMES)
                self.assertTrue(match.complete, match.message)
        match = bod.find_path(tree, bod.parse_path_label("Functons"), vocabulary.NAMES)
        self.assertEqual(match.message, "“Functons” is not a field of the root. Similar: “Functions”")
        # Sin el vocabulario de la interfaz, solo vale la etiqueta canónica.
        self.assertFalse(bod.find_path(tree, bod.parse_path_label("Functions")).complete)

    def test_chinese_terms_and_messages(self) -> None:
        tree = self.script_tree()
        functions = next(index for index, field in enumerate(tree.root.fields) if field.name.text == "Funciones")
        path = (functions, 0, 0)
        canonical = vocabulary.path_text(tree, path)
        i18n.set_language(i18n.CHINESE)
        self.assertEqual(vocabulary.path_label(tree, path), canonical.replace("Funciones", "函数").replace("Parámetros", "参数"))
        self.assertEqual(vocabulary.path_label(tree, ()), "(根)")
        for code in i18n.LANGUAGES:  # Ctrl+G acepta los tres vocabularios en cualquier idioma
            i18n.set_language(code)
            for text in ("函数", "Functions", "Funciones", "FUNCIONES"):
                with self.subTest(idioma=code, texto=text):
                    match = bod.find_path(tree, bod.parse_path_label(text), vocabulary.NAMES)
                    self.assertTrue(match.complete, match.message)
        i18n.set_language(i18n.CHINESE)
        match = bod.find_path(tree, bod.parse_path_label("函"), vocabulary.NAMES)
        self.assertTrue(match.message.startswith("“函”不是 根节点 的字段"), match.message)
        self.assertEqual(bod.find_path(tree, bod.parse_path_label("(根)"), vocabulary.NAMES).path, ())

    def test_aliases_do_not_collide(self) -> None:
        """Ninguna forma de un término, en ningún idioma, nombra a dos términos canónicos distintos."""
        for candidates in (bod.PAIR_LABELS, script.ROOT_FIELDS, (script.PARAMETERS,), (bod.ROOT_LABEL,)):
            seen: dict[str, str] = {}
            for canonical in candidates:
                for variant in i18n.variants(canonical, vocabulary.PATH):
                    with self.subTest(termino=canonical, forma=variant):
                        self.assertEqual(seen.setdefault(bod.fold(variant), canonical), canonical)

    def test_pairs(self) -> None:
        pairs = bod.BodList(bod.MODE_PAIRS, [bod.Pair(bod.Int32.of(1), bod.Int32.of(2))])
        root = bod.BodObject(None, bod.ClassRef(bod.CLASS_NATIVE, None, bod.Name(0, "Test")),
                             [bod.Field(bod.Name(0, "Table"), pairs)])
        tree = bod.BodDocument(4, 1, root)
        i18n.set_language(i18n.ENGLISH)
        self.assertEqual(vocabulary.path_label(tree, (0, 0, 1)), "Table[0].value")
        self.assertEqual(bod.path_label(tree, (0, 0, 1)), "Table[0].valor")
        for text in ("Table[0].value", "Table[0].valor", "Table[0].VALUE"):
            with self.subTest(texto=text):
                self.assertEqual(bod.find_path(tree, bod.parse_path_label(text), vocabulary.NAMES).path, (0, 0, 1))
        self.assertEqual(bod.find_path(tree, bod.parse_path_label("(root)"), vocabulary.NAMES).path, ())
        i18n.set_language(i18n.CHINESE)
        self.assertEqual(vocabulary.path_label(tree, (0, 0, 1)), "Table[0].值")
        for text in ("Table[0].值", "Table[0].value", "Table[0].valor"):
            with self.subTest(texto=text):
                self.assertEqual(bod.find_path(tree, bod.parse_path_label(text), vocabulary.NAMES).path, (0, 0, 1))
        self.assertEqual(bod.find_path(tree, bod.parse_path_label("Table[0].键"), vocabulary.NAMES).path, (0, 0, 0))

    def test_types_and_kinds(self) -> None:
        i18n.set_language(i18n.ENGLISH)
        self.assertEqual(vocabulary.type_text(bod.RawString("x")), "string")
        self.assertEqual(vocabulary.type_text(bod.Int32.of(1)), "int32")
        self.assertEqual(vocabulary.kind_label(1), "Instance")
        self.assertEqual(vocabulary.kind_label(8), "Desc")
        self.assertEqual(vocabulary.kind_label(12), "Type 12")
        i18n.set_language(i18n.CHINESE)
        self.assertEqual(vocabulary.type_text(bod.RawString("x")), "字符串")
        self.assertEqual(vocabulary.kind_label(1), "实例")
        self.assertEqual(vocabulary.kind_label(12), "类型 12")
        i18n.set_language(i18n.ENGLISH)
        # El vocabulario canónico no cambia con el idioma.
        self.assertEqual(bod.type_text(bod.RawString("x")), "cadena")
        self.assertEqual(bod.Note(i18n.Deferred("sin código"), "función").text, "sin código")

    def test_descriptions_follow_the_language(self) -> None:
        document = Document.from_bytes(fixtures.make_obsp())
        info = document.find("death/death_desc")[0]
        path = next(path for path, node in bod.walk(document.bod(info.position).root) if isinstance(node, bod.Int32))
        document.edit(info.position, path, bod.Int32.of(12345).raw)
        spanish = document.undo_description
        self.assertTrue(spanish.startswith("Editar death/death_desc · "))
        i18n.set_language(i18n.ENGLISH)
        self.assertEqual(document.undo_description, "Edit" + spanish.removeprefix("Editar"))
        i18n.set_language(i18n.CHINESE)
        self.assertEqual(document.undo_description, "编辑" + spanish.removeprefix("Editar"))


def find(document: Document, position: int, label: str) -> tuple:
    """La ruta de la etiqueta canónica ``label`` en el objeto ``position``."""
    match = bod.find_path(document.bod(position), bod.parse_path_label(label))
    assert match.complete, match.message
    return match.path


def first_script_literal(document: Document, position: int) -> tuple:
    tree = document.bod(position)
    functions = next(index for index, field in enumerate(tree.root.fields) if field.name.text == script.FUNCTIONS)
    return next(path for path, node in bod.walk(tree.root)
                if path[:1] == (functions,) and isinstance(node, bod.Int32))


def tree_bytes(folder: Path) -> dict[str, bytes]:
    return {path.relative_to(folder).as_posix(): path.read_bytes() for path in sorted(folder.rglob("*")) if path.is_file()}


class LanguageIndependenceChecks(TempDirMixin):
    """El idioma nunca cambia un byte de lo que se guarda, se exporta o se escribe en un parche (criterios 7 y 8)."""

    data: bytes

    def tearDown(self) -> None:
        i18n.reset()

    def edited(self) -> Document:  # pragma: no cover - lo define cada caso
        raise NotImplementedError

    def export_positions(self, document: Document) -> list[int] | None:
        return None

    def test_patch_is_the_same_in_every_language_and_applies_in_the_others(self) -> None:
        from d2scriptviewer import patches

        created = {}
        for code in i18n.LANGUAGES:
            i18n.set_language(code)
            document = self.edited()
            created[code] = (patches.create_patch(self.data, document), document.current_data())
        spanish = created[i18n.SPANISH][0]
        for code in (i18n.ENGLISH, i18n.CHINESE):
            with self.subTest(idioma=code):
                other = created[code][0]
                other["creado"] = spanish["creado"]
                self.assertEqual(patches.dumps(other), patches.dumps(spanish))
        for made_in in i18n.LANGUAGES:
            for applied_in in set(i18n.LANGUAGES) - {made_in}:
                with self.subTest(creado=made_in, aplicado=applied_in):
                    i18n.set_language(applied_in)
                    fresh = Document.from_bytes(self.data)
                    patches.apply_patch(fresh, json.loads(patches.dumps(created[made_in][0])))
                    self.assertEqual(fresh.current_data(), created[made_in][1])

    def test_saving_gives_the_same_file(self) -> None:
        from d2scriptviewer import saving

        saved = {}
        for code in i18n.LANGUAGES:
            i18n.set_language(code)
            document = self.edited()
            target = self.make_temp_dir() / "scripts.obsp"
            result = saving.execute_save(saving.prepare_save(document), target, rotating_backups=False)
            saved[code] = (target.read_bytes(), result.sha256)
        self.assertEqual(saved[i18n.SPANISH], saved[i18n.ENGLISH])
        self.assertEqual(saved[i18n.SPANISH], saved[i18n.CHINESE])

    def test_export_is_the_same(self) -> None:
        from d2scriptviewer import export

        exported = {}
        for code in i18n.LANGUAGES:
            i18n.set_language(code)
            document = self.edited()
            folder = self.make_temp_dir() / "export"
            export.export_document(document, folder, self.export_positions(document))
            exported[code] = tree_bytes(folder)
        self.assertGreater(len(exported[i18n.SPANISH]), 2)
        self.assertEqual(exported[i18n.SPANISH], exported[i18n.ENGLISH])
        self.assertEqual(exported[i18n.SPANISH], exported[i18n.CHINESE])


class FixtureLanguageIndependenceTests(LanguageIndependenceChecks, unittest.TestCase):
    data = fixtures.make_obsp()

    def edited(self) -> Document:
        document = Document.from_bytes(self.data)
        desc = document.find("death/death_desc")[0].position
        document.edit_text(desc, find(document, desc, "Health"), "250")
        document.duplicate_item(desc, find(document, desc, "Tags[0]"))
        document.remove_item(desc, find(document, desc, "Pairs[1]"))
        test = document.find("scripts/test")[0].position
        document.edit_text(test, first_script_literal(document, test), "22")
        return document


@requires_real_file
class RealLanguageIndependenceTests(LanguageIndependenceChecks, unittest.TestCase):
    """Las ediciones de las fases 5 a 7 con el archivo real, y una exportación de muestra."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.data = real_bytes()

    def edited(self) -> Document:
        from d2scriptviewer.references import build_indexes

        document = Document.from_bytes(self.data)
        dictionary = build_indexes(document.obsp).dictionary
        states = document.find("death/playercommon_movestates")[0].position
        document.duplicate_item(states, find(document, states, "MoveStates[0]"))
        document.edit_text(states, find(document, states, "MoveStates[45].JumpImpulse"), "700")
        animations = document.find("death/death_animations")[0].position
        document.edit_text(animations, find(document, animations, "Animations[435].AnimationName"), "D_WScy_Combo04",
                           dictionary)
        pause = document.find("ui_core/pausemenu")[0].position
        document.edit_text(pause, find(document, pause, "Funciones.onInit.0x004E"), "false")
        return document

    def export_positions(self, document: Document) -> list[int]:
        """Uno de cada diez objetos, más las 65 FloatTable y los editados (unos 850)."""
        tables = [info.position for info in document.objects if info.entry.kind == 15]
        return sorted({*range(0, len(document.objects), 10), *tables, *document.modified_positions})


class RealPathChecks:
    """Ctrl+G con las etiquetas de un idioma en todas las filas del archivo real (criterio 9 de la fase 12, 10 de la 13)."""

    language: str
    #: El aviso de los dos campos «StageThreeHealthPct» de ``wailing_host``, en el idioma.
    note: str
    #: Rutas de la guía del modder, en el idioma, con el valor al que llevan.
    guide: tuple[tuple[str, str], ...]

    def tearDown(self) -> None:
        i18n.reset()

    def test_round_trip_in_every_row(self) -> None:
        import time

        i18n.set_language(self.language)
        document = Document.from_bytes(real_bytes())
        started = time.perf_counter()
        rows = 0
        misses = []
        for info in document.objects:
            tree = document.bod(info.position)
            for path, _node in bod.walk(tree.root):
                if not path:
                    continue
                rows += 1
                label = i18n.text(document.full_label(info.position, path))
                location = document.parse_location(label)
                match = bod.find_path(tree, list(location.steps), vocabulary.NAMES)
                if location.position != info.position or match != bod.PathMatch(path, None, ""):
                    misses.append((info.path, path, match.path, match.message))
        elapsed = time.perf_counter() - started
        print(f"\n{type(self).__name__}: {elapsed:.1f} s para {rows:,} filas", file=sys.stderr)
        self.assertEqual(rows, 1_145_518)
        self.assertEqual(misses, [
            ("wailing_host/wailing_host", (6, 6), (6, 6), self.note),
            ("wailing_host/wailing_host", (6, 7), (6, 6), self.note),
        ])
        self.assertLess(elapsed, 180, f"{elapsed:.1f} s para {rows:,} filas")

    def test_paths_from_the_modder_guide(self) -> None:
        i18n.set_language(self.language)
        document = Document.from_bytes(real_bytes())
        for text, value in self.guide:
            with self.subTest(ruta=text):
                location = document.parse_location(text)
                tree = document.bod(location.position)
                match = bod.find_path(tree, list(location.steps), vocabulary.NAMES)
                self.assertTrue(match.complete, match.message)
                self.assertEqual(vocabulary.value_text(bod.resolve(tree, match.path)), value)


@requires_real_file
class RealEnglishPathTests(RealPathChecks, unittest.TestCase):
    language = i18n.ENGLISH
    note = "There are 2 “StageThreeHealthPct” fields in Members: the first one was chosen"
    guide = (
        ("ui_core/pausemenu · Functions.onInit.0x004E", "true"),
        ("ui_core/pausemenu · Funciones.onInit.0x004E", "true"),
        ("death/playercommon_movestates · MoveStates[44].JumpImpulse", "350"),
    )


@requires_real_file
class RealChinesePathTests(RealPathChecks, unittest.TestCase):
    language = i18n.CHINESE
    note = "成员 中有 2 个“StageThreeHealthPct”字段：已选择第一个"
    guide = (
        ("ui_core/pausemenu · 函数.onInit.0x004E", "true"),
        ("ui_core/pausemenu · Functions.onInit.0x004E", "true"),
        ("death/playercommon_movestates · MoveStates[44].JumpImpulse", "350"),
    )


if __name__ == "__main__":
    unittest.main()
