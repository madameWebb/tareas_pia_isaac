# Tarefa 2. Análise das vendas dunha tenda

# Unha tenda quere analizar as vendas realizadas durante varios días. Para iso, dispón dun ficheiro CSV chamado vendas.csv cos seguintes datos:
# Data 	Produto 	Categoría 	Unidades 	Prezo
# 2026-01-02 	Portátil 	Informática 	2 	750
# 2026-01-02 	Rato 	Accesorios 	5 	15
# 2026-01-03 	Teclado 	Accesorios 	3 	30
# 2026-01-03 	Monitor 	Informática 	2 	180
# 2026-01-04 	Portátil 	Informática 	1 	750
# 2026-01-04 	Auriculares 	Accesorios 	4 	25
# 2026-01-05 	Monitor 	Informática 	3 	180
# 2026-01-05 	Rato 	Accesorios 	6 	15

# Realiza un programa en Python utilizando Pandas que permita:

#     Cargar os datos do ficheiro vendas.csv.
#     Mostrar as cinco primeiras filas do DataFrame.
#     Comprobar se existen valores nulos e indicar cantos hai en cada columna.
#     Engadir unha columna chamada Total que calcule o importe de cada venda (Unidades * Prezo).
#     Calcular o importe total das vendas.
#     Calcular cantas unidades se venderon en total.
#     Agrupar as vendas por categoría e calcular o importe total vendido en cada unha.
#     Identificar o produto que xerou máis ingresos.
#     Mostrar unicamente as vendas nas que o importe total sexa superior a 100 €.
#     Gardar o DataFrame resultante nun novo ficheiro chamado vendas_analizadas.csv, sen incluír o índice.
