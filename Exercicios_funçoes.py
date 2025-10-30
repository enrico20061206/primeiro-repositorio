#1. Crie uma função lambda que calcule f(x) = x². Teste com x = 4.
potencia = lambda x: x**2
potencia(4)
#2. Crie uma função lambda que calcule f(x) = 5x - 3. Teste com x = 2.
forumula = lambda x: 5*x -3
forumula(7)
#3. Crie uma função lambda que calcule f(x) = x² + 2x + 1. Teste com x = -1, 0, 1.
forumula_2 = lambda x: x**2 + 2*x + 1
forumula_2(-1)
#4. Crie uma função lambda que calcule f(x, y) = x^2 + 2xy + y^2. Teste com x = 2, y= 4.
forumula_3 = lambda x,y: x**2 + 2*x*y + y**2
forumula_3(2,4)
#5. Crie uma função lambda que calcule f(x, y, z) = x^y+z. Teste com x = 3, y = 2, z=10.
formula_4 = lambda x,y,z: x**y + z
formula_4(3,2,10)
#6. Escreva uma função def lucro(receita, custo) que retorne o lucro da empresa: Lucro = Receita - Custo. Teste com receita = 10.000 e custo = 7.500.
receita = 10000
custo = 7500
def lucro(receita,custo):
    lucro = receita - custo
    return lucro 
lucro(receita,custo)
#7 Escreva uma função def margem_lucro(receita, custo) que calcule a margem de lucro percentual: Margem = (Lucro/Receita) * 100. Teste com receita = 20.000 e custo = 15.000.
receita2 = 20000
custo2 = 15000
L = receita2 - custo2
def margem_lucro(L,receita2):
    margem = (L/receita2)*100 
    return margem
margem_lucro(L,receita2)
#8 Escreva uma função def ponto_equilibrio(custo_fixo, preco, custo_variavel) que calcule a quantidade mínima a ser vendida para não ter prejuízo: Qe = Custo Fixo / (Preço - Custo Variável). Teste com CF = 5.000, preço = 50, custo variável = 30.
CF = 5.000 
preço = 50 
custo_variável = 30
def ponto_equilibrio(CF,preço,custo_variável):
    equilibrio = CF/(preço-custo_variável)
    return equilibrio 
ponto_equilibrio(CF,preço,custo_variável)
