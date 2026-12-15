#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PATCH98.PY - PCIPKT.COM (AT) -> PCIPKT98.COM (PC-98) patcher

VIA VT86C926 用 DOS パケットドライバ PCIPKT.COM は、割り込み
コントローラ (8259 PIC) の操作を AT 互換機のポート前提で行うため、
PC-98 では受信割り込みが処理できず通信できない。
このパッチャーは PIC ポート参照 9 バイトを PC-98 用へ書き換える。

使い方:
    python3 PATCH98.PY PCIPKT.COM [出力ファイル名]
    出力省略時は PCIPKT98.COM

対象入力 (これ以外は拒否する):
    PCIPKT.COM  Packet Driver for DOS Workstations V.2.82 (Nov. 1996)
    サイズ 8,729 バイト
    MD5    46d83793bd23c0249c8f0238e852852f

生成物:
    PCIPKT98.COM
    MD5    222c34f7835d5a90e56c68fbada884bb
"""
import hashlib
import sys

EXPECTED_SIZE = 8729
EXPECTED_MD5 = "46d83793bd23c0249c8f0238e852852f"
RESULT_MD5 = "222c34f7835d5a90e56c68fbada884bb"

# (ファイルオフセット, 旧バイト, 新バイト, 説明)
PATCHES = [
    (0x648, 0x20, 0x00, "EOI master:      AT 20h -> PC-98 00h"),
    (0x64F, 0xA0, 0x08, "EOI slave:       AT A0h -> PC-98 08h"),
    (0x651, 0x62, 0x67, "cascade EOI:     AT IRQ2 -> PC-98 bit7"),
    (0x653, 0x20, 0x00, "cascade EOI mst: AT 20h -> PC-98 00h"),
    (0x7B9, 0x21, 0x02, "IMR master:      AT 21h -> PC-98 02h"),
    (0x7C4, 0xFB, 0x7F, "cascade unmask:  AND FBh -> AND 7Fh"),
    (0x7CF, 0xA1, 0x0A, "IMR slave:       AT A1h -> PC-98 0Ah"),
    (0x7EC, 0x21, 0x02, "IMR master mask: AT 21h -> PC-98 02h"),
    (0x7F3, 0xA1, 0x0A, "IMR slave mask:  AT A1h -> PC-98 0Ah"),
]


def main(argv):
    if len(argv) < 2 or len(argv) > 3:
        print(__doc__)
        return 2
    src = argv[1]
    dst = argv[2] if len(argv) == 3 else "PCIPKT98.COM"

    with open(src, "rb") as f:
        data = bytearray(f.read())

    if len(data) != EXPECTED_SIZE:
        print("エラー: サイズが違います (%d バイト、期待値 %d)"
              % (len(data), EXPECTED_SIZE))
        return 1
    md5 = hashlib.md5(bytes(data)).hexdigest()
    if md5 != EXPECTED_MD5:
        print("エラー: MD5 が違います (%s)" % md5)
        print("対象は PCIPKT.COM V2.82 (MD5 %s) のみです" % EXPECTED_MD5)
        return 1

    for offset, old, new, desc in PATCHES:
        if data[offset] != old:
            print("エラー: オフセット 0x%X が %02X ではありません (%02X)"
                  % (offset, old, data[offset]))
            return 1
        data[offset] = new
        print("0x%03X: %02X -> %02X  %s" % (offset, old, new, desc))

    result_md5 = hashlib.md5(bytes(data)).hexdigest()
    if result_md5 != RESULT_MD5:
        print("エラー: 生成物の MD5 が期待値と違います (%s)" % result_md5)
        return 1

    with open(dst, "wb") as f:
        f.write(bytes(data))
    print("生成完了: %s (%d バイト, MD5 %s)" % (dst, len(data), result_md5))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
