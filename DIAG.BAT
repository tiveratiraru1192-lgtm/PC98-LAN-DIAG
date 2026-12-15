@ECHO OFF
REM ============================================================
REM  PC-98 PCI/LAN diagnostic suite - menu
REM  Run from a writable folder (e.g. B:\DIAG) so DIAG.LOG
REM  can be written. Do NOT run directly from CD/FD.
REM  Recommended order: see README.TXT
REM ============================================================
:MENU
ECHO.
ECHO  ===== PC-98 PCI/LAN DIAG =====
ECHO   1  PCISCAN   PCI enum: BIOS vs direct CF8/CFC
ECHO   2  PICDUMP   8259 PIC IMR/IRR/ISR + IRQ vectors
ECHO   3  NICTEST   NE2000 registers/RAM/loopback/TX/RX
ECHO   4  TXRX      Polled ARP round-trip (main test)
ECHO   5  IRQTEST   Which IRQ vector does the NIC fire?
ECHO   6  PKTTEST   Packet driver API (load driver first)
ECHO   Q  Quit
ECHO.
CHOICE /C:123456Q /N "Select: "
IF ERRORLEVEL 7 GOTO END
IF ERRORLEVEL 6 GOTO P6
IF ERRORLEVEL 5 GOTO P5
IF ERRORLEVEL 4 GOTO P4
IF ERRORLEVEL 3 GOTO P3
IF ERRORLEVEL 2 GOTO P2
IF ERRORLEVEL 1 GOTO P1
GOTO MENU
:P1
PCISCAN
GOTO BACK
:P2
PICDUMP
GOTO BACK
:P3
NICTEST
GOTO BACK
:P4
TXRX
GOTO BACK
:P5
IRQTEST
GOTO BACK
:P6
PKTTEST
GOTO BACK
:BACK
ECHO.
PAUSE
GOTO MENU
:END
ECHO Results are in DIAG.LOG (this folder).
