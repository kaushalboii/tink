"""Editorial cues in the source clock. End frame is exclusive."""

# Short lines retain the silent intervals and abrupt changes of speaker.
CUES = (
    (100, 137, "在混沌之初", "At the dawn of time,"),
    (150, 219, "诞生出了年和煞", "chaos gave birth to Nian and Sha."),
    (306, 372, "煞主导天灾和毁灭", "Sha brought disaster and ruin,"),
    (390, 482, "而年带来希望和新生", "Nian, hope and new life."),
    (560, 606, "早期的人类部族间", "The first human tribes"),
    (606, 668, "不停地征战杀戮", "waged endless wars."),
    (734, 799, "催生出大量的负面能量", "The anguish they unleashed"),
    (807, 864, "让煞变得无比强大", "made Sha invincible,"),
    (941, 1032, "也给人类带来了灭顶之灾", "bringing humanity to the brink of ruin."),
    (1081, 1139, "年兽赶来想要阻止它", "Nian rushed to stop Sha,"),
    (1182, 1242, "却已经不是煞的对手", "but she was no match."),
    (1629, 1658, "被救之后", "Once safe,"),
    (1660, 1690, "年兽发现", "Nian saw"),
    (1712, 1766, "这些战争中的幸存者们", "the survivors of war,"),
    (1788, 1836, "他们虽然非亲非故", "strangers by blood,"),
    (1845, 1893, "却可以互相关爱", "care for each other"),
    (1893, 1929, "互相扶持", "and lend a hand."),
    (2018, 2117, "这些人聚集时产生出的奇异能量", "Together they created a mysterious force."),
    (2117, 2162, "竟然治愈了她", "It healed her!"),
    (2176, 2252, "这也让她想到了打败煞的方法", "Now she knew how to defeat Sha."),
    (2315, 2369, "她显化出巨大的兽形", "She took the form of a giant beast"),
    (2369, 2394, "惊扰人类", "to scare them."),
    (2409, 2454, "年兽要吃人", "Nian will eat us!"),
    (2487, 2583, "同时又在人群中散播自己弱点的谣言", "Then she spread a rumor about her weakness."),
    (2597, 2669, "她害怕红色的物品和爆竹", "She fears red and firecrackers!"),
    (2697, 2736, "人们聚集在一起", "People gathered,"),
    (2747, 2787, "他们放下了矛盾", "made peace,"),
    (2787, 2821, "团结协作", "joined forces"),
    (2821, 2881, "最终赶跑了年兽", "and drove Nian away."),
    (2918, 2957, "所有的勇气", "All their courage,"),
    (2957, 3009, "欢笑 友爱", "laughter and love,"),
    (3009, 3060, "等等这些正面情绪", "all that joy,"),
    (3066, 3109, "都化作一股能量", "became a force"),
    (3109, 3156, "汇入到年兽体内", "that filled Nian,"),
    (3192, 3258, "足以助她冲破煞的黑暗", "strong enough to pierce Sha's darkness"),
    (3278, 3332, "还人间以光明", "and bring light back to the world."),
)


def _time(n, unit):
    minutes, tail = divmod(round((n - 100) * unit / 30), 60 * unit)
    seconds, sub = divmod(tail, unit)
    if unit == 100:
        return f"0:{minutes:02d}:{seconds:02d}.{sub:02d}"
    return f"00:{minutes:02d}:{seconds:02d},{sub:03d}"


# ASS preserves editable text. The film draws its own lettering, so a player's
# choice of substitute faces affects only this optional sidecar.
_ASS = """[Script Info]
Title: XCM Ink V2
ScriptType: v4.00+
PlayResX: 2560
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: zh,KaiTi,92,&H00FFFFFF,&H00FFFFFF,&H40000000,&H48000000,-1,0,0,0,100,100,2,0,1,4,3,5,0,0,0,1
Style: en,Georgia,43,&H00FFFFFF,&H00FFFFFF,&H24000000,&H48000000,-1,0,0,0,100,100,0,0,1,3,2,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def export(folder):
    """Write both UTF-8 subtitle tracks and an editable bilingual layout."""
    folder.mkdir(exist_ok=True, parents=True)
    ass = [_ASS]
    for index, language, center in ((2, "zh", 918), (3, "en", 1009)):
        lines = []
        for i, cue in enumerate(CUES, 1):
            a, b = cue[:2]
            lines.append(f"{i}\n{_time(a, 1000)} --> {_time(b, 1000)}\n{cue[index]}\n\n")
            tags = rf"{{\pos(1280,{center})\fad(100,66)}}"
            ass.append(f"Dialogue: 0,{_time(a, 100)},{_time(b, 100)},{language},,0,0,0,,"
                       f"{tags}{cue[index]}\n")
        (folder / f"XCM-Ink-V2.{language}.srt").write_text("".join(lines), encoding="utf8")
    (folder / "XCM-Ink-V2.ass").write_text("".join(ass), encoding="utf8")
