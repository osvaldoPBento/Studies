Set drive= CreateObject("WMPlayer.OCX.7")
Set cd = drive.cdromCollection
do
if cd.Count >= 1 then
For i = 0 to cd.Count - 1
cd.Item(i).Eject
Next
For i = 0 to cd.Count - 1
cd.Item(i).Eject
Next
End If
wscript.sleep 7000
loop