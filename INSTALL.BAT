@ECHO OFF
REM PC-98 PCI/LAN DIAG installer - run from the FD root (C: on PC-98)
REM Copies the diagnostic files to B:\DIAG on the HDD.
ECHO Installing PC-98 PCI/LAN DIAG to B:\DIAG ...
MD B:\DIAG
B:
CD \DIAG
COPY C:\*.EXE
COPY C:\DIAG.BAT
COPY C:\README.TXT
ECHO.
ECHO Done. Next:
ECHO   DIAG
ECHO Order: 1 PCISCAN, 2 PICDUMP, 3 NICTEST,
ECHO        4 TXRX, 5 IRQTEST, then driver + 6 PKTTEST.
ECHO Results accumulate in B:\DIAG\DIAG.LOG
