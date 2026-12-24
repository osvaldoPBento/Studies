Z = InputBox("Digite o indice do caracter inicial") + 0
A = InputBox("Digite uma frase ou palavra")
B = InputBox("Digite o caractere a ser procurado")

C = Instr(Z,A,B)

MsgBox "O(s) carcter(es) "& B & " está(ão) na posição " & C & " da frase/texto informado"