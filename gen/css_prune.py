#!/usr/bin/env python3
"""KG1: 上書きを重ねてきた CSS から、確実に効いていない宣言を取り除く（ゲームを KG1 に移すときの整理用）。

取り除くのは「同じセレクタ・同じ @media の中で、後ろの規則が同じプロパティを書き直している」宣言だけ。
- 後ろの値が古いブラウザで無効になりうるもの（dvh・svh・color-mix・env() など）は、前の値を代わりとして残す
- 同じ規則の中の重複（`height: 100vh; height: 100dvh;` のような代わり）は触らない
- !important の前の宣言は、後ろも !important のときだけ取り除く
空になった規則は消す。コメントと @keyframes などはそのまま。

使い方: python3 gen/css_prune.py <html> [--write]
"""
import re, sys, tinycss2

FRAGILE = re.compile(r"dvh|svh|lvh|dvw|svw|color-mix|env\(|-webkit-|backdrop|:has|cqw|cqh|text-wrap|oklch|lab\(")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


INNER = {}


def walk(nodes, ctx, out):
    for n in nodes:
        if n.type == "qualified-rule":
            decls = [d for d in tinycss2.parse_declaration_list(n.content, skip_comments=True, skip_whitespace=True) if d.type == "declaration"]
            out.append({"node": n, "ctx": ctx, "sel": norm(tinycss2.serialize(n.prelude)), "decls": decls, "dead": set()})
        elif n.type == "at-rule" and n.lower_at_keyword in ("media", "supports") and n.content is not None:
            inner = tinycss2.parse_rule_list(n.content, skip_comments=False, skip_whitespace=False)
            INNER[id(n)] = inner
            walk(inner, ctx + (n.lower_at_keyword + " " + norm(tinycss2.serialize(n.prelude)),), out)


def prune_css(css):
    top = tinycss2.parse_stylesheet(css, skip_comments=False, skip_whitespace=False)
    rules = []
    walk(top, (), rules)
    by = {}
    for i, r in enumerate(rules):
        by.setdefault((r["ctx"], r["sel"]), []).append(i)
    removed = 0
    for key, idx in by.items():
        for a, i in enumerate(idx):
            for d in rules[i]["decls"]:
                for j in idx[a + 1:]:
                    hit = [e for e in rules[j]["decls"] if e.lower_name == d.lower_name]
                    if not hit:
                        continue
                    e = hit[-1]
                    if FRAGILE.search(tinycss2.serialize(e.value)):
                        continue
                    if d.important and not e.important:
                        continue
                    rules[i]["dead"].add(id(d)); removed += 1
                    break
    # 書き出し
    rmap = {id(r["node"]): r for r in rules}
    def ser(nodes):
        parts = []
        for n in nodes:
            if n.type == "qualified-rule" and id(n) in rmap:
                r = rmap[id(n)]
                keep = [d for d in r["decls"] if id(d) not in r["dead"]]
                if not keep:
                    continue
                if not r["dead"]:
                    parts.append(tinycss2.serialize([n])); continue
                body = "; ".join(norm(d.name + ":" + tinycss2.serialize(d.value)) + (" !important" if d.important else "") for d in keep)
                parts.append(tinycss2.serialize(n.prelude).rstrip() + " { " + body + "; }")
            elif n.type == "at-rule" and id(n) in INNER:
                inner = ser(INNER[id(n)])
                if not inner.strip():
                    continue
                parts.append("@" + n.at_keyword + tinycss2.serialize(n.prelude) + "{" + inner + "}")
            else:
                parts.append(tinycss2.serialize([n]))
        return "".join(parts)
    out = ser(top)
    out = re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", out)
    return out, removed


if __name__ == "__main__":
    path = sys.argv[1]
    html = open(path, encoding="utf-8").read()
    m = re.search(r"(<style>)(.*?)(</style>)", html, re.S)
    css, n = prune_css(m.group(2))
    print(f"取り除いた宣言 {n} 個、CSS {len(m.group(2))} → {len(css)} 文字")
    if "--write" in sys.argv:
        open(path, "w", encoding="utf-8").write(html[:m.start(2)] + css + html[m.end(2):])
