dim sapi, input
input=inputBox("escreve o audio que você quer falar:")
set sapi = CreateObject("sapi.spvoice")
sapi.Speak input