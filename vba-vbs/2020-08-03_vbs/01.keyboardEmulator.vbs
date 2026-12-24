Set wshShell=wscript.CreateObject("WScript.Shell")
wshShell.Run "notepad.exe"
wscript.Sleep 1000
do
Wshshell.SendKeys "Keyboard-Emulator"
Wshshell.SendKeys "to stop this loop run the followig at cmd"
Wshshell.SendKeys "taskkill /f /im wscript.exe"
wscript.Sleep 5000
loop
REM to stop this loop run the followig at cmd
REM taskkill /f /im wscript.exe