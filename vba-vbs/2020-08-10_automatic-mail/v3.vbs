Set Object = CreatObject("Outlook.Application")
Set myNammeSpace = objOL.GetNameSpace("MAPI")
For I = 0 to 3
Set objMail = objOL.CreateItem(0)
With objMail
.Subject = "simples conferência"
.To = "destino@exemplo.com"
.Attachments.add("C:\caminho\caminho\texto.txt")
.Body = "Olá tudo bem," & vbCrlf & "Eu sou uma mensagem automática" & vbCrlf & vbCrflf & vbCrlf & "Caso recebeu essa mensagem indevidamente a exclua"
.Send
End With
Next