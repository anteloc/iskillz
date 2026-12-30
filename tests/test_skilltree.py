"""Offline regression tests for the shipped skill, run with unittest discover -s tests."""
import io
import json
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
from iskillz import cli as st, docsource, documents, subjects


def node(name, *sources, **other):
    return {"name": name, "description": f"Use for {name} tasks.", "sources": list(sources), **other}


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class Workflow(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)
        self.out = self.tmp / "work"
        self.src = self.tmp / "lib/docs"
        write(self.src.parent / "mkdocs.yml", """nav:
- index.md
- Models:
  - models/index.md
- API Reference:
  - api/classes.md
  - api/functions.md
- license.md
""")
        write(self.src / "index.md", "# Lib\n\n[Classes](api/classes.md)")
        write(self.src / "models/index.md", "# Models\n\nTraining.\n")
        write(self.src / "license.md", "# License\n")
        write(self.src / "api/classes.md",
              "# Classes\n[Keys](functions.md#keys) [Other](functions.md#release)\n")
        write(self.src / "api/functions.md",
              "# Functions\n## Keys\nUse ABC.\n### Python\nPy.\n## Release\nCall free_token().")
        self.scoped = {"name": "bindings", "subjects": ["source-1:api-reference"],
                       "exclude": ["resource management"], "package_version": "1.2",
                       "documents": {"source-1/api/classes.md": [],
                                     "source-1/api/functions.md": ["functions/keys"]}}
        self.models = {"name": "models", "subjects": ["source-1:models"],
                       "support": {"source-1/license.md": []}}

    def cli(self, *args, failure=False):
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.object(sys, "argv", ["iskillz", *map(str, args), "--json"]), \
                redirect_stdout(stdout), redirect_stderr(stderr):
            code = st.main()
        self.assertEqual(code, int(failure), stderr.getvalue() + stdout.getvalue()[:1000])
        return json.loads(stdout.getvalue()) if stdout.getvalue() else stderr.getvalue()

    def build(self, *args, **kwargs):
        return self.cli("build", self.src, "-o", self.out, "--base-url",
                        "https://docs.example/lib/", *args, **kwargs)

    def choose(self, *scopes):
        path = self.tmp / "choice.json"
        subjects.save(path, {"skills": list(scopes)})
        return self.cli("select", "-o", self.out, "--file", path)

    def answer(self, name, plan, body="# Guide\n\nLook up details."):
        answers = self.out / "builds" / name / "answers"
        write(answers / "plan.json", json.dumps(plan))
        write(answers / f"{name}.md", body)

    def test_scoped_build_install_and_cache(self):
        first = self.build("--agent", "must-never-run")
        self.assertTrue(first["selection_required"])
        self.assertFalse((self.out / "builds").exists())
        self.assertEqual([x["title"] for x in first["subjects"][:2]], ["Models", "API Reference"])
        self.choose(self.scoped, self.models)
        result = self.build()
        self.assertEqual(len(result["pending"]), 2)
        prompt = Path(result["pending"][0]).read_text()
        self.assertNotIn("## Release", prompt)
        self.assertNotIn("source-1/models/", prompt)
        self.answer("bindings", node("bindings", "source-1/api/classes.md",
                                    children=[node("keys", "source-1/api/functions.md")]))
        self.answer("models", node("models", "source-1/models/index.md", "source-1/license.md"))
        dest = self.tmp / "installed"
        (dest / "models").mkdir(parents=True)
        self.assertTrue(self.build("--to", dest, failure=True)["problems"])
        self.assertFalse((dest / "bindings").exists())
        with patch.object(st.Layout, "prompt", side_effect=AssertionError("cached answer")):
            done = self.build("--to", dest, "--force")
        self.assertEqual(len(done["installed"]), 2)
        self.assertEqual(done["stats"]["prompt_chars"], 0)
        self.assertEqual(done["warnings"], [])
        root = dest / "bindings"
        text = (root / "SKILL.md").read_text()
        self.assertIn("Package `1.2`", text)
        docs = root / st.DOCS
        classes = (docs / "api-classes.md").read_text()
        self.assertIn("api-functions.md#keys", classes)
        self.assertIn("https://docs.example/lib/api/functions.md#release", classes)
        partial = (docs / "api-functions.md").read_text()
        self.assertIn("Excerpt", partial)
        self.assertIn("### Python", partial)
        self.assertNotIn("free_token", partial)
        self.assertEqual(len(list(docs.glob("*.md"))), 2)
        for skill in done["skills"]:
            archive = self.cli("package", skill)["package"]
            self.cli("install", archive, "--to", self.tmp / "zip")
        self.choose(self.scoped | {"instructions": "Python only"}, self.models)
        changed = self.build()
        self.assertEqual(len(changed["pending"]), 1)
        self.assertIn("/bindings/", changed["pending"][0])
        self.assertEqual(changed["skills"], [str(self.out / "skills/models")])
        write(self.src / "models/index.md", "# Models\nUpdated")
        self.assertEqual(len(self.build()["pending"]), 2)

    def test_scope_resolution_and_validation(self):
        self.build()
        self.choose({"name": "keys", "subjects": ["2"], "instructions": "Python keys only"})
        result = self.build()
        prompt = Path(result["pending"][0])
        self.assertIn("functions/keys/python", prompt.read_text())
        response = self.out / "answers/scope" / prompt.with_suffix(".json").name
        subjects.save(response, {"source-1/api/functions.md": ["functions/keys/python"]})
        plan = Path(self.build()["pending"][0]).read_text()
        self.assertNotIn("## Release", plan)
        self.answer("keys", node("keys", "source-1/license.md"))
        self.assertIn("outside selected scope", self.build(failure=True)["problems"][0])
        for bad in [{"name": "../unsafe"}, {"subjects": ["99"]},
                    {"include": ["Resource management"]},
                    {"documents": {"source-1/api/functions.md": ["unknown"]}},
                    {"documents": {"source-1/license.md": []}}]:
            path = self.tmp / "invalid.json"
            subjects.save(path, {"skills": [self.scoped | bad]})
            self.cli("select", "--file", path, "-o", self.out, failure=True)

    def test_explicit_selection_agent_and_deselection(self):
        choice = self.tmp / "selection.json"
        subjects.save(choice, {"skills": [self.scoped, self.models]})
        plans = [
            node("bindings", "source-1/api/functions.md"),
            node("models", "source-1/models/index.md"),
        ]
        replies = [reply for plan in plans for reply in (json.dumps(plan), "# Selected skill")]
        with patch.object(st, "ask", side_effect=replies) as agent:
            result = self.build("--selection", choice, "--agent", "mock")
        self.assertEqual(len(result["skills"]), 2)
        writing = agent.call_args_list[1].args[1]
        self.assertIn("resource management", writing)
        self.assertIn("Use ABC", writing)
        self.assertNotIn("free_token", writing)
        self.choose(self.models)
        self.build()
        self.assertFalse((self.out / "skills/bindings").exists())
        self.assertTrue((self.out / "skills/models/SKILL.md").is_file())
        self.assertTrue(list((self.out / "builds/bindings/previous").rglob("SKILL.md")))

    def test_multi_source_and_split(self):
        other = self.tmp / "second"
        write(other / "index.md", "# Second\n[Models](models.md)\n")
        write(other / "models.md", "# Models\nNew model.\n")
        args = ("build", self.src, other, "-o", self.out)
        subs = self.cli(*args)["subjects"]
        self.assertEqual(len([s for s in subs if s["title"] == "Models"]), 2)
        self.choose({"name": "combined", "subjects": ["source-1:lib", "source-2:second"]},
                    self.scoped | {"documents": {"source-1/api/classes.md": []}},
                    {"name": "keys", "subjects": ["source-1:api-reference"],
                     "documents": {"source-1/api/functions.md": ["functions/keys"]}})
        self.assertEqual(len(self.cli(*args)["pending"]), 3)
        self.answer("combined", node("combined", "source-1/index.md", "source-2/index.md"))
        result = self.cli(*args)
        docs = Path(result["skills"][0]) / st.DOCS
        self.assertEqual({p.name for p in docs.iterdir()}, {"source-1-index.md", "source-2-index.md"})
        self.assertEqual(len(result["pending"]), 2)

    def test_single_page_and_warning(self):
        path = self.tmp / "flat.md"
        write(path, "# Solo\n![pic](images/test.png)")
        args = ("build", path, "-o", self.out)
        self.assertEqual(len(self.cli(*args)["subjects"]), 1)
        self.cli("select", "1", "-o", self.out)
        self.cli(*args)
        self.answer("solo", node("solo", "source-1/flat.md"))
        done = self.cli(*args)
        self.assertTrue(done["warnings"])
        self.assertIn("images/test.png", self.cli("package", done["skills"][0])["warnings"][0])

    def test_published_markdown_build(self):
        source = "https://docs.example/cookbooks.md"
        final = "https://docs.example/v2/cookbooks.md"
        content = ("---\nagent:\n  instructions: Site metadata\n---\n\n"
                   "# Cookbooks\n\n## Extraction\n[Dates](recipes/date.md#usage)\n")
        args = ("build", source, "-o", self.out, "--max-pages", "1")
        with patch("urllib.request.urlopen") as get:
            response = get.return_value.__enter__.return_value
            response.headers = {"Content-Type": "text/markdown; charset=utf-8"}
            response.geturl.return_value = final
            response.read.return_value = content.encode()
            catalog = self.cli(*args)
            self.assertTrue(catalog["selection_required"])
            self.assertEqual(catalog["subjects"][0]["coverage"], "Cookbooks, Extraction")
            work = self.out / "sources/source-1"
            self.assertEqual((work / "fetch/docs/cookbooks.md").read_text(), content)
            taxonomy = subjects.read(work / "taxonomy.json")
            self.assertEqual(taxonomy["provenance"]["source"], final)
            self.assertIn("cookbooks/extraction", taxonomy["tree"]["sections"])
            self.cli("select", "1", "-o", self.out)
            self.cli(*args)
            self.answer("cookbooks", node("cookbooks", "source-1/cookbooks.md"))
            result = self.cli(*args)
            self.assertEqual(get.call_count, 1)
            self.assertEqual(result["warnings"], [])
            doc = Path(result["skills"][0]) / st.DOCS / "cookbooks.md"
            self.assertEqual(doc.read_text(), content.replace("recipes/", "https://docs.example/v2/recipes/"))
            self.cli(*args, "--refresh")
            self.assertEqual(get.call_count, 2)

    def test_markdown_landing_page(self):
        site = "https://docs.example/"
        index = site + "cookbooks.md"
        section = site + "cookbooks/"
        header = ("---\nagent:\n  instructions: Search the site\n---\n\n"
                  "> ## Documentation Index\n> Fetch the index at https://docs.example/llms.txt\n\n")
        footer = "\n\nThis documentation is built and hosted on [Mintlify](https://mintlify.com).\n"
        book = section + "citations.md"
        variant = section + "citations/typescript.md"
        pages = {
            index: ("# Cookbooks\n\n[Outside](https://docs.example/other.md)\n"
                    "[Citations](https://docs.example/cookbooks/citations#example)\n"
                    "[TypeScript](/cookbooks/citations/typescript.md)\n"
                    "[Memory](cookbooks/memory.md)\n"
                    "[Other host](https://elsewhere.test/cookbooks/trap.md)\n"
                    "`[Example](cookbooks/skip.md)`\n"),
            book: "# Citations\n\n## Example\n[Memory](memory.md?x=1#read)\n",
            variant: "# Citations\n[Original](../citations.md)\n",
            section + "memory.md": "# Memory\n[Check][ref]\n\n[ref]: /cookbooks/citations\n",
        }

        def get(url):
            return header + pages[url] + footer, url, "text/markdown"

        with patch.object(docsource, "http_get", side_effect=get) as fetch:
            result = self.cli("build", index, "-o", self.out)
        self.assertCountEqual([c.args[0] for c in fetch.call_args_list], pages)
        self.assertEqual(result["warnings"], [])
        self.assertEqual({s["title"]: len(s["documents"]) for s in result["subjects"]},
                         {"Cookbooks": 1, "Citations": 2, "Memory": 1})
        work = self.out / "sources/source-1"
        mapping = subjects.read(work / "taxonomy.json")["provenance"]["pages"]
        self.assertCountEqual(mapping.values(), pages.keys())
        docs = work / "fetch/docs"
        root = (docs / "cookbooks.md").read_text()
        self.assertTrue(root.startswith("# Cookbooks"))
        self.assertNotIn("Mintlify", root)
        self.assertIn("[Citations](cookbooks/citations.md#example)", root)
        self.assertIn("[Outside](https://docs.example/other.md)", root)
        self.assertIn("[ref]: citations.md", (docs / "cookbooks/memory.md").read_text())
        self.assertIn("(../citations.md)", (docs / "cookbooks/citations/typescript.md").read_text())
        self.assertIn("(memory.md?x=1#read)", (docs / "cookbooks/citations.md").read_text())
        self.cli("select", "source-1:citations", "-o", self.out)
        self.cli("build", index, "-o", self.out)
        self.answer("cookbooks-citations", node("cookbooks-citations",
                                             "source-1/cookbooks/citations.md",
                                             "source-1/cookbooks/citations/typescript.md"))
        done = self.cli("build", index, "-o", self.out)
        self.assertEqual(done["warnings"], [])
        copies = Path(done["skills"][0]) / st.DOCS
        self.assertIn(section + "memory.md?x=1#read", (copies / "cookbooks-citations.md").read_text())
        self.assertIn("(cookbooks-citations.md)", (copies / "cookbooks-citations-typescript.md").read_text())

    def test_markdown_breadth_first_cap_and_alias_fallback(self):
        base = "https://docs.example/guide/"
        pages = {
            "index.md": ("# Start\n[First](first.md) [Next](next) [Again](first.md#two) "
                         "[Outside](../outside.md) [Bad](%2e%2e/escape.md) ![Image](img.png)"),
            "first.md": "# First\n[Start](index.md) [Deep](deep.md)",
            "next": "# Next\n[First](first.md)",
            "deep.md": "# Deep\n[Missing](missing.md)",
        }

        def get(url):
            key = url.removeprefix(base)
            if key in ("next.md", "missing.md"):
                raise docsource.Error("not found " + url)
            return pages[key], url, "text/plain"

        with patch.object(docsource, "http_get", side_effect=get):
            args = ("fetch", base + "index.md", "-o", self.out)
            capped = self.cli(*args, "--max-pages", 3)
            self.assertEqual(capped["pages"], 3)
            self.assertNotIn("deep.md", capped["provenance"]["pages"])
            self.assertEqual(capped["provenance"]["pages"]["next.md"], base + "next")
            full = self.cli(*args)
            self.assertEqual(full["pages"], 4)
            self.assertIn("missing.md", (self.out / "fetch/fetch-warnings.txt").read_text())
            self.assertTrue(self.cli(*args)["cached"])

    def test_explicit_llms_index(self):
        index = "https://docs.example/llms.txt"
        page = "https://docs.example/pages/topic.md"
        responses = {
            index: (f"# Index\n[Topic]({page})", index, "text/plain"),
            page: ("# Topic\n[Back](/llms.txt)", page, "text/markdown"),
        }
        with patch.object(docsource, "http_get", side_effect=responses.__getitem__):
            fetched = self.cli("fetch", index, "-o", self.out, "--max-pages", 2)
        self.assertEqual(fetched["pages"], 2)
        self.assertIn("[Topic](pages/topic.md)", Path(fetched["root"]).read_text())
        self.assertIn("[Back](../llms.md)", (Path(fetched["docs"]) / "pages/topic.md").read_text())

    def test_text_response_without_markdown_suffix(self):
        for i, (path, mime) in enumerate([
                ("guide?format=raw", 'Text/Plain; Charset="iso-8859-1"'),
                ("llms.txt", "text/plain"), ("openapi.yaml", "application/yaml"),
                ("manual", "application/octet-stream"), ("no-header/", "")]):
            url = "https://example.org/" + path
            with self.subTest(path=path), patch("urllib.request.urlopen") as get:
                response = get.return_value.__enter__.return_value
                response.headers = {"Content-Type": mime}
                response.geturl.return_value = url
                response.read.return_value = "Café".encode("latin-1" if i == 0 else "utf-8")
                result = self.cli("fetch", url, "-o", self.out / str(i))
                self.assertEqual(Path(result["root"]).read_text(), "Café")
                self.assertEqual(result["provenance"]["source"], url)

    def test_reject_binary_and_empty_urls(self):
        url = "https://example.org/guide.md"
        for mime, data in [("application/pdf", b"%PDF-1.6"), ("text/plain", b"a\x00b"),
                           ("application/octet-stream", b"\x89PNG"), ("text/markdown", b" ")]:
            with self.subTest(mime=mime), patch("urllib.request.urlopen") as get:
                response = get.return_value.__enter__.return_value
                response.headers = {"Content-Type": mime}
                response.geturl.return_value = url
                response.read.return_value = data
                self.assertIn(url, self.cli("fetch", url, "-o", self.out, failure=True))

    def test_legacy_direct_generate_and_routing(self):
        self.out.mkdir()
        write(self.src / "catalog.md", "# Catalog\n" + "catalog item\n" * 70)
        plan = {"docs_dir": str(self.src), "skill": node("lib", "index.md", children=[
            node("ref", children=[node("classes", "api/classes.md"),
                                  node("options", "catalog.md", kind="reference")]),
            node("decisions", "license.md", guide=True)])}
        subjects.save(self.out / "plan.json", plan)
        pending = self.cli("generate", "-o", self.out)
        self.assertEqual(len(pending["pending"]), 2)
        self.assertEqual(pending["stats"]["direct"], 2)
        self.assertIn("Body budget:", Path(pending["pending"][0]).read_text())
        self.answer_legacy()
        result = self.cli("generate", "-o", self.out)
        self.assertTrue(any("target" in w for w in result["warnings"]))
        root = Path(result["skill"])
        self.assertEqual(self.cli("check", root)["problems"], [])
        self.assertNotIn("references/ref.md", (root / "SKILL.md").read_text())
        self.assertEqual([p.name for p in (root / "references").glob("*.md")], ["decisions.md"])
        self.cli("generate", "-o", self.out, "--only", "options", failure=True)
        self.assertEqual(len(self.cli("generate", "-o", self.out, "--only", "decisions")["pending"]), 1)

    def answer_legacy(self):
        write(self.out / "answers/lib.md", "# Library\n" + "a" * 8100)
        write(self.out / "answers/lib/decisions.md", "# Decisions\nUseful advice")


class Markdown(unittest.TestCase):
    def test_source_spans(self):
        body = """# Guide

- [read `it`](../api/ref.md?q=1#here "Title") and ![logo](../img/logo.png)
- [omit][id] [outside](https://elsewhere.test) [self](#here)
- `[unchanged](../api/ref.md)`
- [nested ![picture](../img/logo.png)](../api/ref.md)

```python
print("[unchanged](../api/ref.md)")
```

[id]: <../other page.md> "More"
"""
        plan = {"provenance": {"": {"base_url": "https://example.com/docs/"}}}
        warnings = []
        rendered = documents.rewrite(body, "using/test.md", {"api/ref.md": "references/docs/api-ref.md"},
                                     plan, {}, warnings)
        expected = body.replace("](../api/ref.md?q", "](api-ref.md?q").replace(
            "../img/logo.png", "https://example.com/docs/img/logo.png").replace(
            "<../other page.md>", "<https://example.com/docs/other%20page.md>").replace(
            ")](../api/ref.md)", ")](api-ref.md)")
        self.assertEqual(rendered, expected)
        self.assertFalse(warnings)

    def test_contents(self):
        body = "## Functions\n" + "".join(f"### f{i}\n\ntext\n\n\n" for i in range(64))
        rendered = st.verbatim(body)
        entries = re.findall(r"- (\d+): (.+)", rendered)
        self.assertEqual(len(entries), 65)
        for line, label in entries:
            self.assertEqual(rendered.splitlines()[int(line) - 1].lstrip("# "), label)

    def test_duplicate_headings_and_self_links(self):
        raw = "# Demo\n## Test\nOne\n## Test\nTwo\n[Skipped](#other)\n## Other\nThree\n"
        excerpt = documents.excerpt(raw, ["demo/test~2"])
        self.assertIn("Two", excerpt)
        self.assertNotIn("One", excerpt)
        plan = {"provenance": {"": {"base_url": "https://example.org/"}}}
        result = documents.rewrite(excerpt, "example.md", {"example.md": "example.md"},
                                   plan, {"example.md": documents.anchors(excerpt)}, [])
        self.assertIn("https://example.org/example.md#other", result)

    def test_web_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            url = "https://docs.example/v2/index.html"
            site = docsource.HtmlSite(url, Path(tmp), 10)
            site.pages[url] = '<main><a href="api/">API</a></main>'
            site.pages[url.replace("index.html", "api/index.html")] = "<main>API</main>"
            result = site.convert()
            info = result["provenance"]
            self.assertEqual(documents.upstream(info, "api/index.md", False),
                             "https://docs.example/v2/api/index.html")


class MoonshineRegression(unittest.TestCase):
    """Read the frozen example as a fixture. No sibling checkout or network required."""

    def test_baseline_links_and_prompt_cost(self):
        baseline = ROOT / "tests/fixtures/moonshine"
        before = baseline / "moonshine-voice"
        warnings = []
        self.assertEqual(st.check_tree(before, warnings), [])
        self.assertEqual(len(warnings), 102)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            plan = subjects.read(baseline / "plan.json")
            plan["docs_dir"] = str(out / "original")
            plan["provenance"] = {"": {"base_url": "https://example.org/docs/"}}
            # Recover the original source paths from the plan, stripping the old generated TOC.
            for n, _, _ in st.walk(plan["skill"]):
                for key in n.get("sources", []):
                    raw = (before / st.doc_file(key)).read_text()
                    raw = raw.split("<!-- Verbatim copy starts below. -->\n\n")[-1]
                    write(out / "original" / key, raw)
            layout = st.Layout(plan)
            self.assertEqual(layout.counts, {"groups": 1, "direct": 4, "guides": 7})
            chars = sum(len(layout.prompt(n, ancestors)) for n, _, ancestors in layout.writers)
            self.assertLess(chars, 414029 * 0.6)
            warnings = []
            bodies = {here: "# " + n["name"] for n, here, _ in layout.writers}
            layout.write(bodies, out, warnings)
            after = out / "moonshine-voice"
            self.assertEqual(st.check_tree(after, warnings), [])
            self.assertEqual(warnings, [])
            c_api = (after / st.doc_file("api/c-api.md")).read_text()
            self.assertEqual(len(re.findall(r"^ *- \d+: ", c_api, flags=re.M)), 64)
            self.assertIn("api-options.md#embeddings", c_api)
            self.assertIn("using-transcription.md#transcription-event-flow", c_api)
            self.assertNotIn("references/reference.md", (after / "SKILL.md").read_text())

    def test_language_tabs_and_trigger_evidence(self):
        docs = ROOT / "tests/fixtures/moonshine/moonshine-voice/references/docs"
        quick = (docs / "quickstart.md").read_text()
        python = documents.excerpt(quick, ["quickstart/python"])
        self.assertIn("pip install moonshine-voice", python)
        self.assertNotIn("npm install", python)
        self.assertNotIn('=== "iOS"', python)
        terms = subjects.feature_terms((docs / "models-domain-customization.md").read_text())
        self.assertIn("LoRA", terms)
        self.assertIn("moonshine-voice[finetune]", terms)
        self.assertIn("speaker identification (diarization)",
                      subjects.feature_terms((docs / "index.md").read_text()))


class Package(unittest.TestCase):
    def test_prompts_ship_with_the_package(self):
        for name in ("planning.md", "writing.md"):
            self.assertTrue((st.REFS / name).is_file(), name)

    def test_command_is_named_iskillz(self):
        out = io.StringIO()
        with patch.object(sys, "argv", ["iskillz", "--help"]), redirect_stdout(out), \
                self.assertRaises(SystemExit):
            st.main()
        self.assertTrue(out.getvalue().startswith("usage: iskillz"))
