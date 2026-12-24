MsgBox "hello world",VBYesNO, "Aviso"
Dim burlando,sistema,entrada
sistema=5
burlando=10
burlandosistema=sistema+burlando
if burlando>sistema then
	msgbox "burlandosistema"
elseif (burlando=sistema) then
	msgbox "igual"
else
	msgbox "valor maior"
end if
entrada=inputbox("digite sua entrada: ")
msgbox entrada