Option Compare Database
Option Explicit
_____________________________________________________________________________________________________________________________________________________________________________________________

	Public Sub BUSCA_ESTE_CEP_RAPIDO_AI_PRA_MIM()
		Dim CEP As String
		Dim httpRequest As Object 'WinHttp.WinHttpRequest or MSXML20
		Dim arrHeaders
		Dim countHeaders As Long
		Dim htmlDoc As MSHTML.HTMLDocument
		Dim resposta As String
		Dim corpoTabelaCep As Object
		Dim contLinhasTabela As Long
		Dim auxElemTab
		Dim auxElemValue
		CEP = InputBox("Digite o CEP", "BORA BUSCAR O ENDEREÇO!")
		If CEP = "" Then Exit Sub

		 'Set httpRequest = CreatObject("WinHttp.WinHttpRequest.5.1")
		 'Set httpRequest = CreatObject("MSXML2.serverXMLHTTP")
		Set httpRequest = New MSXML2.ServerXMLHTTP60

		arrHeaders = Array("Content-Type", "applications/x-www-form-urlencoded" _
					, "User-Agent", "Mozila/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/73.0.3683.103 Safari/537.36 OPR/60.0.3255.95")

		With httpRequest
		     .Open "POST",http://www.buscacep.correios.com.br/sistemas/buscacep/resultadoBuscaCepEndereco.cfm
		     For countHeaders = LBound(arrHeaders) To UBound(arrHeaders) Step 2
		     .setRequestHeaders arrHeaders(countHeaders), arrHeaders(conutarrHeaders + 1)
		     Next
		     .send "relaxation=" & CEP & "&tipoCEP=ALL&semelhante=N"
		     Set htmlDoc = New MSHTML.HTMLDocument
		     htmlDoc.body.innerHTML = .responseText
		     Set auxElemTab = htmlDoc.getElementsByClassName("tmptabela") (0).getElemtsByTagName("TH")
		     Set auxElemValue = htmlDoc.getElementsByClassName("tmptabela") (0).getElemtsByTagName("TD")

		     For contLinhasTabel = 0 to (auxElemTab.length - 1)
			resposta = resposta & auxElemTab(contLinhasTabela).innerText & " " & auxElemValue(contLinhasTabela).innerText & vbNewLine
		     Next contLinhasTabela
		     MsgBox Resposta
		End With

	End Sub