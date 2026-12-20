#!/usr/bin/env python3
"""Generate restrained, minimalist daily anime quote SVGs (dark & light)."""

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
    },
    {
        "speaker": "フリーレン",
        "work": "葬送のフリーレン",
        "jp": "「魔法はイメージの世界だ。イメージできないものは実現できない。」",
        "zh": "魔法是想象的世界，无法想象的事物就无法实现。",
    },
    {
        "speaker": "折木 奉太郎",
        "work": "氷菓",
        "jp": "「やらなくてもいいことなら、やらない。やらなければいけないことなら手短に。」",
        "zh": "没必要的事就不做，必要的事就尽快解决。",
    },
    {
        "speaker": "スパイク・スピーゲル",
        "work": "Cowboy Bebop",
        "jp": "「死にに行くわけじゃない。本当に生きているか確かめに行くんだ。」",
        "zh": "我不是去赴死，只是去确认自己是不是真的活着。",
    },
    {
        "speaker": "草薙 素子",
        "work": "攻殻機動隊",
        "jp": "「ネットは広大だわ。」",
        "zh": "网络真是无边无际啊。",
    },
    {
        "speaker": "ルーシー",
        "work": "Cyberpunk: Edgerunners",
        "jp": "「夢があるなら、最後まで手放さないで。」",
        "zh": "如果心怀梦想，就到最后都不要松手。",
    },
    {
        "speaker": "戦場ヶ原 ひたぎ",
        "work": "化物語",
        "jp": "「あれがデネブ、アルタイル、ベガ。君は指さす夏の大三角。」",
        "zh": "那是天津四、牛郎星与织女星——你指着夜空中的夏季大三角。",
    },
    {
        "speaker": "桜島 麻衣",
        "work": "青春ブタ野郎シリーズ",
        "jp": "「世界がどんなに変わっても、忘れたくない記憶がある。」",
        "zh": "无论世界怎样改变，总有些记忆是不想忘记的。",
    },
    {
        "speaker": "遠坂 凛",
        "work": "Fate/stay night",
        "jp": "「後悔するくらいなら、最初から全力でやりなさいよ。」",
        "zh": "与其事后后悔，不如从一开始就倾尽全力。",
    },
    {
        "speaker": "ナナチ",
        "work": "メイドインアビス",
        "jp": "「憧れは止められねぇもんだな。」",
        "zh": "憧憬这种东西，果然是无法阻挡的啊。",
    },
    {
        "speaker": "狡噛 慎也",
        "work": "PSYCHO-PASS",
        "jp": "「法が人を守るんじゃない。人が法を守るんだ。」",
        "zh": "不是法律在保护人，而是人在守护法律。",
    },
    {
        "speaker": "後藤 ひとり",
        "work": "ぼっち・ざ・ろっく！",
        "jp": "「好きなことの前では、少しだけ前に進める気がする。」",
        "zh": "在热爱的事物面前，总觉得自己能稍微往前迈出一步。",
    },
    {
        "speaker": "夏目 貴志",
        "work": "夏目友人帳",
        "jp": "「優しいものに触れると、少しだけ強くなれる気がする。」",
        "zh": "每当触碰到温柔的事物，就觉得自己也能变得更坚强一点。",
    },
    {
        "speaker": "私",
        "work": "四畳半神話大系",
        "jp": "「好機は常に目の前にぶら下がっている。」",
        "zh": "良机总是悬在眼前，只看你愿不愿意伸手抓住。",
    },
]


def render_svg(quote: dict[str, str], theme: str, date_str: str) -> str:
    dark = theme == "dark"
    bg1 = "#0b101b" if dark else "#f8fafc"
    bg2 = "#111827" if dark else "#f1f5f9"
    border = "#1e293b" if dark else "#cbd5e1"
    jp_col = "#f1f5f9" if dark else "#0f172a"
    zh_col = "#94a3b8" if dark else "#475569"
    meta_col = "#64748b" if dark else "#64748b"
    accent_top = "#38bdf8" if dark else "#0284c7"
    accent_bot = "#818cf8" if dark else "#4f46e5"

    speaker = html.escape(quote["speaker"])
    work = html.escape(quote["work"])
    jp = html.escape(quote["jp"])
    zh = html.escape(quote["zh"])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 124" width="820" height="124" role="img" aria-label="Daily Anime Quote ({theme})">
  <defs>
    <linearGradient id="qBg_{theme}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="qBar_{theme}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{accent_top}"/>
      <stop offset="100%" stop-color="{accent_bot}"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="818" height="122" rx="12" fill="url(#qBg_{theme})" stroke="{border}" stroke-width="1.4"/>
  <rect x="22" y="22" width="3.5" height="80" rx="1.75" fill="url(#qBar_{theme})"/>

  <text x="40" y="45" font-family="'Yu Gothic UI', 'Hiragino Kaku Gothic ProN', 'PingFang SC', 'Segoe UI', 'Microsoft YaHei', sans-serif" font-size="15.5" font-weight="600" fill="{jp_col}">{jp}</text>
  <text x="48" y="72" font-family="'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif" font-size="13" fill="{zh_col}">{zh}</text>

  <text x="48" y="99" font-family="'Segoe UI', 'PingFang SC', 'Yu Gothic UI', 'Microsoft YaHei', sans-serif" font-size="11.5" font-weight="600" fill="{accent_top}">— {speaker} <tspan fill="{meta_col}" font-weight="400">· {work}</tspan></text>
  <text x="794" y="99" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" letter-spacing="0.8" fill="{meta_col}">DAILY LOG · {date_str}</text>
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
