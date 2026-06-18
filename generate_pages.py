import os

BASE = "/home/claude/leaf-your-mark"

# slug -> (display label, base color, n_sharing, n_cards)
THEMES = {
    'ewa':    ('EwA',    '#674EA7', 3, 3),
    'igv':    ('iGV',    '#F85A40', 3, 3),
    'ogv':    ('oGV',    '#F85A40', 3, 3),
    'igte':   ('iGTe',   '#F48924', 2, 2),
    'ogta':   ('oGTa',   '#0CB9C1', 2, 2),
    'brande': ('Brande', '#336A29', 3, 3),
    'bd':     ('BD',     '#FFC845', 2, 2),
    'fnl':    ('FnL',    '#00C16E', 3, 3),
    'tm':     ('TM',     '#674EA7', 4, 4),
}

# precomputed RGB-lerp monochrome ramps (accent, accent_dark, accent_light, accent_lighter, page_bg, text)
RAMPS = {
    'ewa':    ('#674EA7', '#463572', '#BBAFD7', '#DED8EC', '#F3F1F8', '#342754'),
    'igv':    ('#F85A40', '#A93D2C', '#FCB5A9', '#FDDBD5', '#FEF2F0', '#7C2D20'),
    'ogv':    ('#F85A40', '#A93D2C', '#FCB5A9', '#FDDBD5', '#FEF2F0', '#7C2D20'),
    'igte':   ('#F48924', '#A65D18', '#FACA9C', '#FDE5CF', '#FEF6ED', '#7A4412'),
    'ogta':   ('#0CB9C1', '#087E83', '#92E0E3', '#CAF0F1', '#ECF9FA', '#065C60'),
    'brande': ('#336A29', '#23481C', '#A3BC9F', '#D2DED0', '#EFF3EE', '#1A3514'),
    'bd':     ('#FFC845', '#AD882F', '#FFE6AB', '#FFF3D6', '#FFFBF0', '#806422'),
    'fnl':    ('#00C16E', '#00834B', '#8CE3BE', '#C7F1DF', '#EBFAF3', '#006037'),
    'tm':     ('#674EA7', '#463572', '#BBAFD7', '#DED8EC', '#F3F1F8', '#342754'),
}

NAV_ORDER = ['ewa', 'igv', 'ogv', 'igte', 'ogta', 'brande', 'bd', 'fnl', 'tm']

LEAF_SVG = '<svg viewBox="0 0 32 32" width="46" height="46"><path d="M16 3C22 6 26 12 24 18C22 24 19 27.5 16 29C13 27.5 10 24 8 18C6 12 10 6 16 3Z" fill="currentColor"/><path d="M16 8C15 14 15 20 16 27" stroke="white" stroke-opacity=".55" stroke-width="1.4" stroke-linecap="round" fill="none"/></svg>'

def nav_html(current_slug):
    items = ['<li><a href="../index.html">Home</a></li>']
    for slug in NAV_ORDER:
        label = THEMES[slug][0]
        active = ' class="active"' if slug == current_slug else ''
        items.append(f'<li><a href="{slug}.html"{active}>{label}</a></li>')
    return "\n      ".join(items)

def sharing_items(n):
    blocks = []
    for i in range(1, n + 1):
        blocks.append(f"""        <div class="sharing-item">
          <div class="sharing-image">
            <!-- TODO: thay bằng ảnh thật, ví dụ <img src="../assets/images/{{slug}}-sharing-{i}.jpg" alt=""> -->
            <span>Ảnh sharing {i}</span>
          </div>
          <div class="sharing-text">
            <strong>Tên Team Leader {i}</strong>
            <!-- TODO: nội dung sharing thật của Team Leader {i} -->
            Đây là đoạn placeholder cho phần chia sẻ kinh nghiệm làm Team Leader.
            Hãy thay bằng câu chuyện thật, có thể là một bài học, một kỷ niệm,
            hoặc lời khuyên dành cho người kế nhiệm.
          </div>
        </div>""")
    return "\n".join(blocks)

def card_blocks(n, slug):
    blocks = []
    for i in range(1, n + 1):
        blocks.append(f"""        <div class="flip-card">
          <div class="flip-card-inner">
            <div class="flip-card-front">{LEAF_SVG}</div>
            <div class="flip-card-back">
              <p><!-- TODO: dán message thật (~100-150 chữ) từ predecessor #{i} của {THEMES[slug][0]} vào đây --></p>
            </div>
          </div>
        </div>""")
    return "\n".join(blocks)

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{label} — Leaf Your Mark</title>
<link rel="stylesheet" href="../css/style.css">
<link rel="stylesheet" href="../css/subpage.css">
<style>
  :root{{
    --accent: {accent};
    --accent-dark: {accent_dark};
    --accent-light: {accent_light};
    --accent-lighter: {accent_lighter};
    --page-bg: {page_bg};
    --page-text: {text};
    --page-accent: {accent};
  }}
</style>
</head>
<body>

<header class="site-nav">
  <div class="container">
    <a href="../index.html" class="brand">Leaf Your Mark</a>
    <button class="nav-toggle" aria-label="Mở menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
    <ul class="nav-links">
      {nav}
    </ul>
  </div>
</header>

<main>
  <section class="sub-hero">
    <div class="container">
      <p class="rollcall-eyebrow">RollCall</p>
      <p class="rollcall-line1"><!-- TODO: dòng 1 — ví dụ tên/vai trò --></p>
      <p class="rollcall-line2"><!-- TODO: dòng 2 — ví dụ một câu tagline ngắn --></p>
    </div>
  </section>

  <section class="sharing-section">
    <div class="container">
      <h2>Sharing about Team Leader experience</h2>
      <div class="sharing-list">
{sharing}
      </div>
    </div>
  </section>

  <section class="messages-section">
    <div class="container">
      <h2><span class="messages-bell" aria-hidden="true">🔔</span>Ting ting! You receive some messages from your predecessors!</h2>
      <p class="messages-hint">Bấm vào từng chiếc lá để đọc lời nhắn</p>
      <div class="cards-row">
{cards}
      </div>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="container">Leaf Your Mark — {label}</div>
</footer>

<script src="../js/main.js"></script>
</body>
</html>
"""

os.makedirs(os.path.join(BASE, "pages"), exist_ok=True)

for slug, (label, base_color, n_share, n_card) in THEMES.items():
    accent, accent_dark, accent_light, accent_lighter, page_bg, text = RAMPS[slug]
    html = PAGE_TEMPLATE.format(
        label=label,
        nav=nav_html(slug),
        accent=accent,
        accent_dark=accent_dark,
        accent_light=accent_light,
        accent_lighter=accent_lighter,
        page_bg=page_bg,
        text=text,
        sharing=sharing_items(n_share).replace("{slug}", slug),
        cards=card_blocks(n_card, slug),
    )
    path = os.path.join(BASE, "pages", f"{slug}.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", path)
