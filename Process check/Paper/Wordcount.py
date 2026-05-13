import re, pathlib

# p=pathlib.Path(r'e:\vscode\BISM3206-A1\Paper\49109706.tex')
p=pathlib.Path(r'D:\Software_yun\A_code\BISM3206-A1\Paper\49109706.tex')

tex=p.read_text(encoding='utf-8')
# keep only document body
m=re.search(r'\\begin\{document\}(.*)\\end\{document\}', tex, flags=re.S)
body=m.group(1) if m else tex
# remove title page
body=re.sub(r'\\begin\{titlepage\}.*?\\end\{titlepage\}', ' ', body, flags=re.S)
# remove figure/table environments (including captions inside)
body=re.sub(r'\\begin\{figure\}\[H\].*?\\end\{figure\}', ' ', body, flags=re.S)
body=re.sub(r'\\begin\{table\}\[H\].*?\\end\{table\}', ' ', body, flags=re.S)
# keep section titles as normal words
body=re.sub(r'\\section\{([^}]*)\}', r' \1 ', body)
# drop LaTeX commands
body=re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?', ' ', body)
# normalize escaped symbols
body=body.replace('\\&',' and ').replace('\\%',' ').replace('\\_','_')
# count words (letters/numbers with optional apostrophe/hyphen)
words=re.findall(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*", body)
print('WORD_COUNT_EXCL_TITLE_FIG_TABLE=', len(words))
print('SAMPLE_LAST_30=', ' '.join(words[-30:]))