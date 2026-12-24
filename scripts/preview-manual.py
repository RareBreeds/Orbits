#!/usr/bin/env python3
"""Preview the user manual in manual/ as it will look on the VCV Library.

Renders each manual/*.md page into a copy of its live VCV Library page, so it has the
Library's stylesheet, header and module screenshot, and writes the pages to
build/manual-preview/. Needs pandoc. Without a network connection, the pages get a plain
template with no styling.

    scripts/preview-manual.py          # build the preview
    scripts/preview-manual.py --open   # build it and open it in a browser

It follows the Library's rules for manuals
(https://vcvrack.com/manual/PluginGuide#User-manuals): manual/plugin.md is the plugin's
page and manual/<module slug>.md a module's, any other manual/<page>.md is an extra page,
raw HTML isn't rendered, and a YouTube link alone in its own paragraph becomes an embedded
video. The Library's own Markdown renderer may differ in small ways.
"""

import argparse
import concurrent.futures
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import webbrowser

LIBRARY = "https://library.vcvrack.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANUAL = os.path.join(ROOT, "manual")
OUT = os.path.join(ROOT, "build", "manual-preview")

MANUAL_DIV = '<div class="library-manual" id="manual">'

# pandoc's GFM reader passes raw HTML through whatever its options say, so show it as text, as the Library does.
RAW_HTML_AS_TEXT = """
function RawInline(el) return pandoc.Str(el.text) end
function RawBlock(el) return pandoc.Plain({pandoc.Str(el.text)}) end
"""

FALLBACK_TEMPLATE = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="https://vcvrack.com/style.css">
<style>body {{ max-width: 50em; margin: 2em auto; padding: 0 1em; font-family: sans-serif; }}</style>
</head><body><h2>{title}</h2>
""" + MANUAL_DIV + """</div>
</body></html>
"""

BANNER = ('<p style="background:#fff3cd;color:#333;padding:8px;border-radius:4px">'
          'Local preview of <code style="background:none;color:inherit;padding:0">manual/{name}</code>{note}. The Library\'s own Markdown renderer '
          'may differ in small ways.</p>')


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "manual-preview"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.read().decode("utf-8")
    except Exception:  # Offline, or a page the Library doesn't have yet.
        return None


def render(path, lua_filter):
    # #### headings become <h5>, as on the Library.
    result = subprocess.run(["pandoc", "--from=gfm+smart", "--to=html", "--wrap=none", "--shift-heading-level-by=1",
                             "--lua-filter=" + lua_filter, path], capture_output=True, text=True, check=True)
    body = result.stdout

    # A YouTube link alone in a paragraph is embedded.
    def embed(match):
        url = html.unescape(match.group(1))
        video = re.search(r"(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]+)", url)
        start = re.search(r"[?&]t=(\d+)", url)
        src = "https://www.youtube.com/embed/" + video.group(1) + ("?start=" + start.group(1) if start else "")
        return ('<p><iframe width="560" height="315" src="' + src + '" frameborder="0" '
                'allowfullscreen></iframe></p>')

    body = re.sub(r'<p><a href="(https?://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/)[^"]+)">[^<]*</a></p>',
                  embed, body)

    # Links to other pages of the manual go to their previews; external links open a new tab.
    body = re.sub(r'href="([\w.-]+)\.md(#[^"]*)?"', lambda m: 'href="' + m.group(1) + ".html" + (m.group(2) or "") + '"',
                  body)
    body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', body)
    return body


def absolute(page):
    # VCV's script (logins and the cart) fails outside vcvrack.com and only slows the page down, and its web fonts
    # are only served to vcvrack.com, so leave both out.
    page = re.sub(r"<script\b[^>]*>.*?</script>", "", page, flags=re.S)
    page = re.sub(r'<link[^>]*cloud\.typography\.com[^>]*>', "", page)
    # The template's own links and images are relative to the Library.
    page = re.sub(r'((?:href|src)=")/(?!/)', r"\1" + LIBRARY + "/", page)
    return re.sub(r'(srcset="|, )/(?!/)', r"\1" + LIBRARY + "/", page)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--open", action="store_true", help="open the preview in a browser")
    args = parser.parse_args()

    if not shutil.which("pandoc"):
        sys.exit("preview-manual: pandoc is needed (https://pandoc.org/installing.html)")

    with open(os.path.join(ROOT, "plugin.json")) as f:
        plugin = json.load(f)
    plugin_slug = plugin["slug"]
    module_slugs = {module["slug"] for module in plugin.get("modules", [])}

    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    if os.path.isdir(os.path.join(MANUAL, "images")):
        shutil.copytree(os.path.join(MANUAL, "images"), os.path.join(OUT, "images"))

    lua_filter = os.path.join(OUT, "raw-html-as-text.lua")
    with open(lua_filter, "w") as f:
        f.write(RAW_HTML_AS_TEXT)

    def library_url(stem):
        # Module pages and extra pages are both at <plugin slug>/<name>.
        return LIBRARY + "/" + plugin_slug + ("" if stem == "plugin" else "/" + stem)

    pages = sorted(name for name in os.listdir(MANUAL) if name.endswith(".md"))
    urls = {library_url(name[:-3]) for name in pages} | {library_url("plugin")}
    with concurrent.futures.ThreadPoolExecutor() as pool:
        fetched = dict(zip(urls, pool.map(fetch, urls)))
    templates = {url: page if page and MANUAL_DIV in page else None for url, page in fetched.items()}

    def template(url):
        return templates[url]

    for name in pages:
        stem = name[:-3]
        url = library_url(stem)

        # A page that isn't on the Library yet, such as a new extra page, borrows the plugin page's layout.
        live = template(url) or template(library_url("plugin"))
        note = " (an extra page)" if stem != "plugin" and stem not in module_slugs else ""
        if live is None:
            live = FALLBACK_TEMPLATE.format(title=html.escape(stem))
            note += " (couldn't reach the Library, so shown without its layout)"

        start = live.index(MANUAL_DIV) + len(MANUAL_DIV)
        end = live.index("</div>", start)  # The rendered manual holds no <div>s, as raw HTML isn't allowed.
        page = absolute(live[:start]) + render(os.path.join(MANUAL, name), lua_filter) + absolute(live[end:])
        page = page.replace(MANUAL_DIV, BANNER.format(name=html.escape(name), note=note) + MANUAL_DIV, 1)

        with open(os.path.join(OUT, stem + ".html"), "w") as f:
            f.write(page)
        print(os.path.relpath(os.path.join(OUT, stem + ".html"), os.getcwd()))

    os.remove(lua_filter)
    if args.open:
        first = "plugin.html" if "plugin.md" in pages else pages[0][:-3] + ".html"
        webbrowser.open("file://" + os.path.join(OUT, first))


if __name__ == "__main__":
    main()
