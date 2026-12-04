"""Gold line illustrations for the challenge images (viewBox 0 0 64 64, stroke = currentColor)."""

_P = {
    "key": '<circle cx="20" cy="32" r="10"/><circle cx="20" cy="32" r="3.5"/><path d="M30 32H56M48 32v8M54 32v6"/>',
    "blossom": "".join(f'<ellipse cx="32" cy="18" rx="7" ry="11" transform="rotate({a} 32 32)"/>'
                       for a in (0, 72, 144, 216, 288)) + '<circle cx="32" cy="32" r="4"/>',
    "spark": '<path d="M32 6l6.5 19.5L58 32l-19.5 6.5L32 58l-6.5-19.5L6 32l19.5-6.5z"/><path d="M52 8v8M48 12h8"/>',
    "compass": '<circle cx="32" cy="32" r="23"/><path d="M32 14l7 18-7 18-7-18z"/><circle cx="32" cy="32" r="2.5"/>'
               '<path d="M32 4v4M32 56v4M4 32h4M56 32h4"/>',
    "sun": '<circle cx="32" cy="32" r="11"/>' + "".join(
        f'<path d="M32 9v-5" transform="rotate({a} 32 32)"/>' for a in range(0, 360, 45)),
    "mirror": '<ellipse cx="32" cy="25" rx="15" ry="19"/><path d="M32 44v10M21 56h22"/>'
              '<path d="M25 27q7 7 14 0"/><path d="M26 18q3-4 7-4"/>',
    "notebook": '<rect x="13" y="8" width="38" height="48" rx="4"/><path d="M21 20h22M21 29h22M21 38h12"/>'
                '<path d="M37 46l4 4 9-10"/>',
    "book": '<path d="M6 15q13-5 26 3q13-8 26-3v36q-13-5-26 3q-13-8-26-3z"/><path d="M32 18v36"/>'
            '<path d="M12 24q8-2 14 1M12 32q8-2 14 1M38 25q6-3 14-1M38 33q6-3 14-1"/>',
    "headphones": '<path d="M12 40v-8a20 20 0 0 1 40 0v8"/><rect x="8" y="38" width="11" height="17" rx="4"/>'
                  '<rect x="45" y="38" width="11" height="17" rx="4"/>',
    "pen": '<path d="M44 8l12 12-30 30-14 3 3-14z"/><path d="M39 13l12 12"/><path d="M10 59h44"/>',
    "star": '<path d="M32 7l7.6 15.8 17.4 2.4-12.6 12.2 3 17.2L32 46.4l-15.4 8.2 3-17.2L7 25.2l17.4-2.4z"/>',
    "heart": '<path d="M32 54C13 41 7 30 12 21c5-8 15-8 20 1c5-9 15-9 20-1c5 9-1 20-20 33z"/>',
    "moon": '<path d="M40 8a24 24 0 1 0 16 36a19 19 0 1 1-16-36z"/><path d="M50 12v6M47 15h6"/>',
    "pause": '<circle cx="32" cy="32" r="23"/><path d="M26 22v20M38 22v20"/>',
    "bubble": '<path d="M12 12h40a6 6 0 0 1 6 6v20a6 6 0 0 1-6 6H28L16 54V44h-4a6 6 0 0 1-6-6V18a6 6 0 0 1 6-6z"/>'
              '<path d="M18 25h28M18 33h18"/>',
}


def icon(name, size=64, stroke=2.6):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" fill="none" stroke="currentColor" '
            f'stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round">{_P[name]}</svg>')


# 每一天的代表插图（预告帖和完成卡用）
DAY_ICON = {1: "key", 2: "spark", 3: "sun", 4: "book", 5: "moon", 6: "bubble", 7: "blossom"}
