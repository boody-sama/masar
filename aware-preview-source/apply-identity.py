from pathlib import Path

html_path = Path("app/src/main/assets/index.html")
html = html_path.read_text(encoding="utf-8")

changes = [
    (
        '</style>\n<link rel="stylesheet" href="aware-typography.css" data-aware-typography="true">',
        '</style>\n<link rel="stylesheet" href="aware-glass-theme.css" data-aware-glass-theme="true">\n<link rel="stylesheet" href="aware-typography.css" data-aware-typography="true">',
        "glass stylesheet link",
    ),
    (
        '</header><main>${content}</main>',
        '</header><main class="pattern-${page}">${content}</main>',
        "per-section geometric pattern hook",
    ),
    (
        '</section>\n<section class="card"><div class="card-head"><div><div class="card-title">وعدك لليوم',
        '</section>\n<section class="insight-card" aria-label="فكرة AWARE"><div class="insight-kicker">فكرة AWARE</div><p class="insight-quote">الكسل والتسويف هي نتيجة إشباع أماكن الرغبة في التنفيذ.</p></section>\n<section class="card"><div class="card-head"><div><div class="card-title">وعدك لليوم',
        "AWARE core insight",
    ),
]

for old, new, label in changes:
    count = html.count(old)
    if count != 1:
        raise SystemExit(f"Expected one match for {label}, found {count}.")
    html = html.replace(old, new, 1)

html_path.write_text(html, encoding="utf-8")
print("Applied AWARE glass identity, section patterns, and core insight.")
