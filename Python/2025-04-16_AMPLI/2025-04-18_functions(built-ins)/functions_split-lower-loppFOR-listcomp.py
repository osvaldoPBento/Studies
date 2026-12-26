linguagens = ["Python", "Java", "JavaScript", "C", "C#", "C++", "Swift", "Go", "Kotlin"]
# "Python, Java, JavaScript, C, C#, C++, Swift, Go, Kotlin".split()
# Essa sintaxe produz o mesmo resultado que a linha 1
print("Antes da listcomp = ", linguagens)
# LISTCOMP *
linguagens = [item.lower() for item in linguagens] # * A listcomp é uma forma pythônica de escrever um for.
print("\nDepois da listcomp = ", linguagens)
--------------------------------------------------------------------------------------------------------