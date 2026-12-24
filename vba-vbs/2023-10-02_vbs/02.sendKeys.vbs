dim x
x=10
Set novobjeto=Wscript.CreateObject("Wscript.Shell"")
novobjeto.Run "notepad.exe"
WScript.Sleep 1000
novobjeto.SendKeys "alo"
WScript.Sleep 1000
novobjeto.Run "cmd"
Sub burlando (hello,hi)
MsgBox hello+hi
End SUb
do
burlando 10,12
WScript.Sleep 6000
loop while>1