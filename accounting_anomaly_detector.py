# Sistema de Detecção de Anomalias em Dados Contábeis
# Utiliza Isolation Forest para identificar lançamentos suspeitos em planilhas Excel

# Imports
import pandas as pd
from sklearn.ensemble import IsolationForest

# Carregar os dados da planilha Excel
print("\nCarregando os dados do arquivo Excel...")
dados = pd.read_excel('entrada/dados_contabilidade.xlsx', sheet_name='Lancamentos')

# Pré-processamento básico dos dados
print("\nConvertendo coluna 'Data' para formato datetime...")
dados['Data'] = pd.to_datetime(dados['Data'])

print("\nCalculando valor absoluto dos lançamentos para análise...")
dados['Valor_Abs'] = dados['Valor'].abs()

# Codificar variáveis categóricas (Tipo e Categoria) numericamente
print("\nCodificando variáveis categóricas 'Categoria' e 'Tipo'...")
dados_encoded = pd.get_dummies(dados[['Categoria', 'Tipo']], drop_first=True)

print("\nConcatenando variáveis codificadas com a variável numérica...")
dados_modelo = pd.concat([dados[['Valor_Abs']], dados_encoded], axis=1)

# Treinar o modelo Isolation Forest para detecção de anomalias
print("\nTreinando modelo Isolation Forest para detectar anomalias...")
modelo = IsolationForest(contamination=0.1, random_state=42)
dados['Anomalia'] = modelo.fit_predict(dados_modelo)

# Converter resultados do modelo em labels compreensíveis
print("\nConvertendo resultados do modelo em categorias 'Normal' e 'Anomalia'...")
dados['Anomalia'] = dados['Anomalia'].map({1: 'Normal', -1: 'Anomalia'})

# Exibir resultados
print("\nDetecção de Anomalias nos Dados Contábeis:\n")
print(dados[['ID_Lancamento', 'Data', 'Categoria', 'Valor', 'Tipo', 'Anomalia']])

# Salvar resultados numa nova planilha Excel
print("\nSalvando resultados em uma nova planilha Excel...")
dados.to_excel('saida/dados_contabilidade_com_anomalias.xlsx', index=False)

print("\nProcesso finalizado.\n")
