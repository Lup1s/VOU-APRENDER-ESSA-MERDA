# ============================================================
#  EXERCÍCIO 10 — Merge Sort do Zero
#  Nível: Avançado
#  Tema: Merge Sort, recursão, dividir e conquistar
# ============================================================
#
#  Implemente o MERGE SORT completamente do zero.
#
#  COMO FUNCIONA:
#  1. Se a lista tem 0 ou 1 elemento → já está ordenada (base)
#  2. Divide a lista na METADE
#  3. Ordena a metade ESQUERDA recursivamente
#  4. Ordena a metade DIREITA recursivamente
#  5. MESCLA as duas metades ordenadas em uma só
#
#  Crie DUAS FUNÇÕES separadas:
#
#  merge_sort(lista)
#  → divide e chama recursivamente
#  → retorna a lista ordenada
#
#  mesclar(esquerda, direita)
#  → recebe duas listas JÁ ORDENADAS
#  → combina em uma única lista ordenada
#  → compara o primeiro de cada lista, pega o menor,
#    e avança nessa lista — repete até ambas esgotarem
#
#  REQUISITOS:
#  1. NÃO use sort(), sorted() ou qualquer função pronta
#
#  2. Adicione prints para VISUALIZAR o processo:
#     print(f"Dividindo: {lista}")
#     print(f"Mesclando: {esq} + {dir} → {resultado}")
#
#  3. Conte o total de COMPARAÇÕES feitas na mesclagem
#
#  4. Compare com o número de comparações do Bubble Sort
#     para a mesma lista e exiba os dois valores
#
#  💡 Dica para a mesclagem:
#     Use dois índices i=0 e j=0, um para cada lista.
#     Compare esq[i] com dir[j], adicione o menor
#     no resultado e avance o índice correspondente.
#
# ============================================================

# SEU CÓDIGO AQUI
