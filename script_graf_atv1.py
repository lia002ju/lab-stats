import matplotlib.pyplot as plt
import pandas as pd

#indicando o arquivo a ser lido
dados = pd.read_table('Escala Seminários online - Omicas (Single-Cell, Metagenomica, bulk RNA-Seq e outros) - Página5.tsv')
df = pd.DataFrame(dados)

#definindo o tamanho do gráfico
plt.figure(figsize=(10, 8))

#ajustando as características gerais
plt.bar(df['Categoria'], df['total'], color='blue', width= 0.5)

#configurando as legendas
plt.rc('xtick', labelsize=12)
plt.rc('ytick', labelsize=12) 
plt.xlabel('Categoria', fontsize=14, labelpad=14)
plt.ylabel('Quantidade de artigo', fontsize=14, labelpad=14)
plt.title('Seminário Online', fontsize=16)


plt.savefig('grafico_seminario.png')


