REM PRECISA DE PROGRAMA : "BLAT.exe" (url : "http://sourceforge.net/projects/blat/files/latest/download?source=files")
REM	Descompactar o BLAT.exe e colocar dentro de "C:\windows\system32"
REM	Deste modo não é necessário especificar o caminho do "BLAT.exe" ; somente o comando "blat.exe" e o programa será executado.

@echo off
del c:\copiaarquivo.txt
net use r: \\"IP ORIGEM/PASTA"
net use t: \\"IP DESTINO/PASTA"
xcopy /y /e /d /c r:\*.* t:\pastas >> c:\copiaarquivo.txt
net use r: /delete
net use t: /delete
set Subject="ASSUNTO DO E-MAIL"
set Sender="ENDEREÇO DE E-MAIL QUE VAI ENVIAR"
set Receiver="ENDEREÇO DE E-MAIL QUE VAI RECEBER"
set Server="IP DO SERVIDOR DE E-MAIL"
set Source=C: \copiaarquivo.txt
blat.exe "%source%" -to %Receiver% - subject %Subject% -f %Sender% -server %Server%
-------------------------------------------------------------------------------------