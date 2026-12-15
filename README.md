 PC-98 PCI/LAN診断プログラム一式 + PCIPKT98パッチャー
 MS-DOS6.2 / Windows3.1 用
 Tiraruの電脳遊園地 / NOVACORE
================================================================

■ How this?

  PC-9821Xa7のPCI LANボード（MELCO LGY-PCI-TR、またはVIA VT86C926チップ）をMS-DOS6.2 / Windows3.1で
  使えるようにする過程で作った診断ツール群と、
  AT互換機用DOSパケットドライバ「PCIPKT.COM」を
  PC-98用に直す9バイトパッチのパッチャーです。

  犯人はカードでもケーブルでも二重化でもなく、
  AT用ドライバが割り込みコントローラ（8259 PIC）の操作を
  ATポート前提で行っていたことでした。
  PC-98のPICポートはPCATとは違うものを使っています
  
    PC/AT: IMR 21h/A1h、EOI 20h/A0h、カスケード IRQ2
    PC-98: IMR 02h/0Ah、EOI 00h/08h、カスケード bit7

■ 対象

  ・VIA VT86C926系PCI LANボード（LGY-PCI-TR 等）
  
  ・PCIスロットのあるPC-98（機種は問いません。山猫/渡来豚機でも。
    IRQやI/Oアドレスはドライバが自動検出します）
    
  ・チップが違うLANボード（Realtek、Intel等）や
    CバスのLANボードには使えません。

■ 実績

  PC-9821Xa7（K6-2、メモリ約80MB）にて:
  
  ・Trumpet Winsock の Ping 31/31、損失 0%
  
  ・Internet Explorer1.6 Beta（Win3.1用）で
    私の個人サイト「Tiraruの電脳遊園地(レガシー版)」を表示

■ 同梱物

  PCISCAN.EXE  PCI列挙（BIOS経由 vs 直接CF8/CFCの比較）
  
  PICDUMP.EXE  PICのIMR/IRR/ISRとIRQベクタ表
  
  NICTEST.EXE  NE2000レジスタ/RAM/ループバック/TX/RX
  
  TXRX.EXE     割り込みなしポーリング送受信（本命テスト）
  
  IRQTEST.EXE  NICの割り込みがどのIRQに届くかを数えるカウンタ
  
  PKTTEST.EXE  パケットドライバAPIテスト
  
  UNMASK6.EXE  PC-98 PICへのIRQ6のEOI+アンマスク（切り分け用）
  
  W31TEST.EXE  Win3.1用Winsockテスト（実機未検証）
  
  DIAG.BAT     メニュー
  
  INSTALL.BAT  FDからB:\DIAGへコピーするインストーラ
  
  PATCH98.PY   PCIPKT.COM -> PCIPKT98.COMパッチャー

  ※ PCIPKT98.COM本体は同梱していません。
    VIA純正ドライバの改変バイナリを再配布しないためです。
    お手持ちのPCIPKT.COMにPATCH98.PYを適用してください。

■ パッチの作り方

  対象: PCIPKT.COM
  
        Packet Driver for DOS Workstations V.2.82 (Nov. 1996)
        8,729バイト
        MD5 46d83793bd23c0249c8f0238e852852f
        
  実行: python3 PATCH98.PY PCIPKT.COM
  
  生成: PCIPKT98.COM
  
        MD5 222c34f7835d5a90e56c68fbada884bb
        
  パッチャーは入力のサイズとMD5を検証してから書き換えます。
  対象以外のファイルには適用できません。

  パッチ内容（9バイト）:
  
    0x648: 20 -> 00  EOI master
    0x64F: A0 -> 08  EOI slave
    0x651: 62 -> 67  カスケード EOI（IRQ2 -> bit7）
    0x653: 20 -> 00  カスケード EOI master
    0x7B9: 21 -> 02  IMR master
    0x7C4: FB -> 7F  カスケードマスク解除 AND 値
    0x7CF: A1 -> 0A  IMR slave
    0x7EC: 21 -> 02  IMR master（マスク側）
    0x7F3: A1 -> 0A  IMR slave（マスク側）

■ 使い方（Windows 3.1 でネット接続）

  DOSで:
  
    PCIPKT98 -W 0x60
    
    WINPKT 0x60
    
    WIN
    
  Windows3.1が起動したら Trumpet Winsock（TCPMAN）を
  起動し、開いたままにしてください（閉じると止まります）。
  
  Trumpet設定例（DHCPが無いので固定IP）:
  
    Driver: Packet driver
    IP address: 192.168.0.98（環境に合わせて変更）
    Netmask: 255.255.255.0
    Gateway / DNS: 192.168.0.1（ルーターのアドレス）
    Vector: 60（16進表記。96 ではありません）
    MTU: 1500
    
  あとはブラウザでサイトを開くだけです。
  現代のTLS(https)は使えないので、平文HTTP(http)のサイト向けです。

■ 診断ツールの使い方

  書き込み可能なフォルダ（例 B:\DIAG）にコピーして
  DIAG.BATを実行してください。結果はDIAG.LOGに追記されます。
  
  推奨順: 1 PCISCAN、2 PICDUMP、3 NICTEST、4 TXRX、
          5 IRQTEST、ドライバ常駐後に 6 PKTTEST。
  NICTEST / TXRX / IRQTEST はパケットドライバ常駐中は
  実行しないでください（再起動してから）。
  IRQTEST中はCtrl-Cを押さないでください（中断は ESC）。
  EEPROM/NVRAM への書き込みや恒久設定変更は行いません。

■ 注意

  ・自己責任で使ってください。動作保証はありません。
  
  ・古い機械です。冷えた状態での長時間の負荷や、
    不安定な状態での書き込み作業は避けてください。

  是非PC-98のPCI LANボードでインターネットに繋げたい
  超コアなド変態はどうぞ。

■ リンク

  個人サイト「Tiraruの電脳遊園地」
    http://servurger.f5.si:8000/
    （ソフトウェア欄から配布zipもダウンロードできます。
      平文HTTPなのでWin3.1のIEからも開けます）
  
  note「PC-9821のWindows 3.1が、2026年のLANに
        住み始めた日 Part.1」
    https://note.com/tiraru_tivera/n/n50adcc9fb1d4
  
  note Part.2（ブラウザ戦争と個人サイト表示達成の話）も
  あります。
