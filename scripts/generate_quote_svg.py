#!/usr/bin/env python3
"""Generate daily-rotating Galgame / Visual Novel dialog box SVGs (dark & light)."""

from __future__ import annotations

import argparse
import datetime
import html
from pathlib import Path

QUOTES = [
    {
        "speaker": "牧瀬 紅莉栖",
        "work": "STEINS;GATE",
        "jp": "「誰にも未来は分からない。だから、可能性は無限なんだよ。」",
        "zh": "没有人能预知未来，正因如此，可能性才是无限的。",
        "tag": "WORLDLINE 1.048596%",
    },
    {
        "speaker": "フリーレン",
        "work": "葬送のフリーレン",
        "jp": "「魔法はイメージの世界だ。イメージできないものは実現できない。」",
        "zh": "魔法是想象的世界，无法想象的事物就无法实现。",
        "tag": "GRIMOIRE LOG",
    },
    {
        "speaker": "桜島 麻衣",
        "work": "青春ブタ野郎シリーズ",
        "jp": "「世界がどんなに変わっても、忘れたくない記憶がある。」",
        "zh": "无论世界怎样改变，总有些记忆是不想忘记的。",
        "tag": "ADOLESCENCE SYNDROME",
    },
    {
        "speaker": "後藤 ひとり",
        "work": "ぼっち・ざ・ろっく！",
        "jp": "「陰キャでも、好きなことの前では輝けるって信じたい！」",
        "zh": "就算是社恐，也想相信在热爱的事物面前能够闪闪发光！",
        "tag": "STARRY LIVE HOUSE",
    },
    {
        "speaker": "ヴァイオレット",
        "work": "ヴァイオレット・エヴァーガーデン",
        "jp": "「『愛してる』を、知りたくて、ここまで来ました。」",
        "zh": "为了知晓「爱」的含义，我才一路走到了这里。",
        "tag": "AUTO MEMORIES DOLL",
    },
    {
        "speaker": "遠坂 凛",
        "work": "Fate/stay night",
        "jp": "「後悔するくらいなら、最初から全力でやりなさいよ。」",
        "zh": "与其事后后悔，不如从一开始就倾尽全力吧。",
        "tag": "STARLIGHT CIRCUIT",
    },
    {
        "speaker": "ナナチ",
        "work": "メイドインアビス",
        "jp": "「んなぁ〜、憧れは止められねぇもんだな。」",
        "zh": "嗯呐～憧憬这种东西，果然是无法阻挡的啊。",
        "tag": "ABYSS LAYER",
    },
    {
        "speaker": "ルーシー",
        "work": "Cyberpunk: Edgerunners",
        "jp": "「夢があるなら、最後まで手放さないで。」",
        "zh": "如果心怀梦想，就到最后都不要松手。",
        "tag": "NIGHT CITY // MOON",
    },
    {
        "speaker": "折木 奉太郎",
        "work": "氷菓",
        "jp": "「やらなくてもいいことなら、やらない。やらなければいけないことなら手短に。」",
        "zh": "没必要的事就不做，必要的事就尽快解决。（省电模式启动中）",
        "tag": "ENERGY SAVING MODE",
    },
    {
        "speaker": "平沢 唯",
        "work": "けいおん！",
        "jp": "「楽しいことは、みんなで分け合うともっと楽しくなるよ！」",
        "zh": "开心的事情，和大家一起分享就会变得更加开心哦！",
        "tag": "AFTER SCHOOL TEA TIME",
    },
    {
        "speaker": "錦木 千束",
        "work": "リコリス・リコイル",
        "jp": "「やりたいこと、最優先でいこうよ！」",
        "zh": "想做的事情，就放在最优先去做吧！",
        "tag": "CAFE LYCORECO",
    },
    {
        "speaker": "夏目 貴志",
        "work": "夏目友人帳",
        "jp": "「優しいものに触れると、少しだけ強くなれる気がする。」",
        "zh": "每当触碰到温柔的事物，就觉得自己也能变得更坚强一点。",
        "tag": "BOOK OF FRIENDS",
    },
    {
        "speaker": "鹿目 まどか",
        "work": "魔法少女まどか☆マギカ",
        "jp": "「希望を抱くことが間違いだなんて、絶対に言わせない。」",
        "zh": "绝不允许任何人说，怀抱希望是一件错误的事。",
        "tag": "SOUL GEM SHINE",
    },
    {
        "speaker": "戦場ヶ原 ひたぎ",
        "work": "化物語",
        "jp": "「あれがデネブ、アルタイル、ベガ。君は指さす夏の大三角。」",
        "zh": "那是天津四、牛郎星与织女星——你指着夜空中的夏季大三角。",
        "tag": "STARRY NIGHT",
    },
    {
        "speaker": "宮園 かをり",
        "work": "四月は君の嘘",
        "jp": "「君の心の中に、私は住めたかな。」",
        "zh": "我是否也能，住进你的心里呢。",
        "tag": "SPRING MELODY",
    },
    {
        "speaker": "古河 渚",
        "work": "CLANNAD",
        "jp": "「好きなものを好きって言える毎日が、いちばん幸せです。」",
        "zh": "能把喜欢的事物大声说喜欢，这样的每一天就是最幸福的。",
        "tag": "DANGO DAIKAZOKU",
    },
]


def render_svg(quote: dict[str, str], theme: str, date_str: str) -> str:
    dark = theme == "dark"
    bg1 = "#141026" if dark else "#fff8fc"
    bg2 = "#1d1536" if dark else "#f5f3ff"
    border = "#4c3575" if dark else "#f3d0e6"
    inner_border = "#352454" if dark else "#f5d0fe"
    tab_bg = "#2b1c4a" if dark else "#fce7f3"
    tab_border = "#f472b6" if dark else "#ec4899"
    speaker_col = "#fbcfe8" if dark else "#be185d"
    work_col = "#c4b5fd" if dark else "#7c3aed"
    jp_col = "#fdf4ff" if dark else "#2e1065"
    zh_col = "#c4b5fd" if dark else "#6b21a8"
    hud_col = "#94a3b8" if dark else "#7e22ce"
    accent = "#f472b6" if dark else "#ec4899"
    accent2 = "#38bdf8" if dark else "#0ea5e9"
    pill_bg = "#1e1638" if dark else "#ffffff"
    pill_border = "#3f2d63" if dark else "#e9d5ff"

    speaker = html.escape(quote["speaker"])
    work = html.escape(quote["work"])
    jp = html.escape(quote["jp"])
    zh = html.escape(quote["zh"])
    tag = html.escape(quote["tag"])

    # Compute nameplate width cleanly for CJK + Latin characters
    name_label = f"✦ {quote['speaker']} · {quote['work']}"
    char_units = sum(1.52 if ord(ch) > 127 else 0.85 for ch in name_label)
    tab_width = max(210, min(520, int(char_units * 8.2 + 34)))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 162" width="820" height="162" role="img" aria-label="Daily Anime Quote Galgame Dialog ({theme})">
  <defs>
    <linearGradient id="qBg_{theme}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="qAccent_{theme}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="50%" stop-color="#c084fc"/>
      <stop offset="100%" stop-color="{accent2}"/>
    </linearGradient>
    <style>
      .blink {{ animation: bl 1.2s ease-in-out infinite; }}
      .tw {{ animation: tw 2.8s ease-in-out infinite; }}
      @keyframes bl {{ 0%, 100% {{ opacity: 1; transform: translateY(0px); }} 50% {{ opacity: 0.25; transform: translateY(2px); }} }}
      @keyframes tw {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
    </style>
  </defs>

  <!-- Main Galgame dialogue box -->
  <rect x="6" y="24" width="808" height="132" rx="16" fill="url(#qBg_{theme})" stroke="{border}" stroke-width="1.6"/>
  <rect x="13" y="31" width="794" height="118" rx="11" fill="none" stroke="{inner_border}" stroke-width="1" stroke-dasharray="4 4"/>
  <!-- Top accent ribbon line -->
  <rect x="28" y="24" width="764" height="2.5" rx="1.25" fill="url(#qAccent_{theme})" opacity="0.85"/>

  <!-- Character Nameplate Tab -->
  <rect x="26" y="7" width="{tab_width}" height="32" rx="16" fill="{tab_bg}" stroke="{tab_border}" stroke-width="1.4"/>
  <text x="44" y="27.5" font-family="'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Yu Gothic UI', 'Microsoft YaHei', sans-serif" font-size="13" font-weight="700" fill="{speaker_col}">✦ {speaker}  <tspan fill="{work_col}" font-weight="600" font-size="11.5">·  {work}</tspan></text>

  <!-- Right top tag pill -->
  <rect x="634" y="10" width="160" height="24" rx="12" fill="{pill_bg}" stroke="{pill_border}" stroke-width="1"/>
  <text x="714" y="25.5" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9.5" font-weight="700" letter-spacing="0.8" fill="{work_col}">{tag}</text>

  <!-- Dialogue Content -->
  <text x="36" y="78" font-family="'Yu Gothic UI', 'Hiragino Kaku Gothic ProN', 'PingFang SC', 'Segoe UI', 'Microsoft YaHei', sans-serif" font-size="16" font-weight="700" fill="{jp_col}">{jp}</text>
  <text x="44" y="108" font-family="'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif" font-size="13.5" font-weight="500" fill="{zh_col}">{zh}</text>

  <!-- Bottom Galgame HUD micro-controls -->
  <line x1="34" y1="124" x2="786" y2="124" stroke="{inner_border}" stroke-width="1"/>
  <text x="36" y="141" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10" font-weight="600" letter-spacing="1" fill="{hud_col}">DAILY ANIME QUOTE  ·  {date_str}</text>

  <g transform="translate(518, 130)">
    <text x="0" y="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10" font-weight="700" letter-spacing="1" fill="{hud_col}">AUTO<tspan dx="14">SKIP</tspan><tspan dx="14">LOG</tspan><tspan dx="14">SAVE</tspan></text>
    <text class="blink" x="224" y="11" font-family="'Segoe UI', sans-serif" font-size="11.5" font-weight="800" fill="{accent}">▼ NEXT</text>
  </g>

  <!-- Tiny corner sparkles -->
  <path class="tw" d="M 784 52 L 786 57 L 791 59 L 786 61 L 784 66 L 782 61 L 777 59 L 782 57 Z" fill="{accent}"/>
  <circle class="tw" cx="768" cy="48" r="2" fill="{accent2}"/>
</svg>
'''


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default="dist", help="Output directory for generated SVGs")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    tz_cn = datetime.timezone(datetime.timedelta(hours=8))
    now = datetime.datetime.now(tz_cn)
    day_index = now.timetuple().tm_yday % len(QUOTES)
    quote = QUOTES[day_index]
    date_str = now.strftime("%Y.%m.%d")

    (out_dir / "quote-dark.svg").write_text(render_svg(quote, "dark", date_str), encoding="utf-8")
    (out_dir / "quote-light.svg").write_text(render_svg(quote, "light", date_str), encoding="utf-8")
    print(f"Generated daily quote SVGs ({date_str}): {quote['speaker']} - {quote['work']}")


if __name__ == "__main__":
    main()
