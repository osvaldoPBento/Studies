Set drive=CreateObject("WMPlayer.OCX.7")
Set cd = drive.cdromCollection
do
cd.item(i)Eject
wscript.sleep 7000
loop