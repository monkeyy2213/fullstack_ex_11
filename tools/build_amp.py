"""Сборка AMP-версии index-amp.html из index-css.html (задание 4) и css/style.css.
Запуск:  python3 tools/build_amp.py   (из корня проекта)"""
import re, sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
src = (root / 'index-css.html').read_text(encoding='utf-8')
css = (root / 'css/style.css').read_text(encoding='utf-8')

BOILERPLATE = ('<style amp-boilerplate>body{-webkit-animation:-amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:-amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:-amp-start 8s steps(1,end) 0s 1 normal both;animation:-amp-start 8s steps(1,end) 0s 1 normal both}@-webkit-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}</style>'
               '<noscript><style amp-boilerplate>body{-webkit-animation:none;-moz-animation:none;-ms-animation:none;animation:none}</style></noscript>')

# ---------- CSS ----------
css = css.replace('url("../img/', 'url("img/').replace('url("../fonts/', 'url("fonts/')
# img -> amp-img
css = css.replace('img {\n  max-width: 100%;\n  height: auto;\n  border: 0;\n  vertical-align: middle;\n}',
                  'amp-img {\n  vertical-align: middle;\n}')
css = css.replace('.plan__platforms img + img', '.plan__platforms amp-img + amp-img')
# AMP разрешает transition только для opacity/transform/visibility — убираем остальные
css = re.sub(r'\n  transition: background-color 0\.2s;', '', css)
# телефон теперь обёртка div с responsive-картинкой внутри: ширина задаётся обёрткой
css = css.replace('.hero__phone {\n  flex: 0 0 auto;\n  margin-right: -166px;',
                  '.hero__phone {\n  flex: 0 0 auto;\n  width: 923px;\n  margin-right: -166px;')
assert '!important' not in css and 'transition: background' not in css and 'width: 923px' in css and 'amp-img + amp-img' in css

# ---------- HTML ----------
body = src[src.index('<body>'):]
# телефон: responsive-картинка в обёртке
body = re.sub(r'<img class="hero__phone" src="([^"]+)" width="(\d+)" height="(\d+)" alt="([^"]*)">',
              r'<div class="hero__phone"><amp-img src="\1" width="\2" height="\3" layout="responsive" alt="\4"></amp-img></div>', body)
# остальные картинки фиксированного размера
body = re.sub(r'<img ((?:class="[^"]*" )?)src="([^"]+)" width="(\d+)" height="(\d+)" alt="([^"]*)">',
              r'<amp-img \1src="\2" width="\3" height="\4" layout="fixed" alt="\5"></amp-img>', body)
assert '<img' not in body
# форма: в AMP нужен https-адрес и target
body = body.replace('<form class="subscribe" action="#" method="post">',
                    '<form class="subscribe" method="get" action="https://example.com/subscribe" target="_top">')
assert 'example.com/subscribe' in body

title = re.search(r'<title>(.*?)</title>', src).group(1)
desc = re.search(r'<meta name="description" content="([^"]*)">', src).group(1)

head = f'''<!doctype html>
<html amp lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,minimum-scale=1,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="index.html">
{BOILERPLATE}
<script async src="https://cdn.ampproject.org/v0.js"></script>
<script async custom-element="amp-form" src="https://cdn.ampproject.org/v0/amp-form-0.1.js"></script>
<style amp-custom>
{css}</style>
</head>
'''
out = head + body
(root / 'index-amp.html').write_text(out, encoding='utf-8')
print('index-amp.html', len(out.encode()), 'байт; CSS', len(css.encode()), 'байт')
