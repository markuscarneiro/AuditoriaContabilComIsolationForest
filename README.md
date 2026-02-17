# Sistema de Detecção de Anomalias em Dados Contábeis

Sistema inteligente para auditoria automatizada de planilhas Excel contábeis, utilizando Machine Learning para identificar lançamentos suspeitos e anomalias em dados financeiros.

## 📋 Sobre o Projeto

Este projeto implementa um sistema de detecção de anomalias voltado para auditoria contábil, analisando lançamentos financeiros em planilhas Excel e identificando automaticamente padrões atípicos que podem indicar erros, fraudes ou inconsistências nos dados.

## 🤖 Modelo de Machine Learning

### Isolation Forest

O projeto utiliza o algoritmo **Isolation Forest**, uma técnica de aprendizado não-supervisionado especialmente eficaz para detecção de anomalias.

#### Por que Isolation Forest?

**Vantagens do modelo escolhido:**

1. **Não requer dados rotulados**: Funciona sem necessidade de exemplos prévios de fraudes ou anomalias, ideal para cenários onde dados históricos de anomalias são escassos ou inexistentes.

2. **Eficiência computacional**: Possui complexidade linear O(n), tornando-o extremamente rápido mesmo com grandes volumes de dados contábeis.

3. **Alto desempenho com dados desbalanceados**: Projetado especificamente para detectar outliers em datasets onde anomalias são raras (geralmente menos de 10% dos dados).

4. **Robusto a ruído**: Menos sensível a outliers que não são anomalias verdadeiras, reduzindo falsos positivos.

5. **Interpretabilidade**: O conceito de "isolamento" é intuitivo - anomalias são mais fáceis de isolar pois possuem características distintas.

6. **Multidimensional**: Analisa múltiplas variáveis simultaneamente (valor, categoria, tipo de lançamento), capturando padrões complexos.

#### Como funciona?

O Isolation Forest isola observações construindo árvores de decisão aleatórias. Anomalias requerem menos partições para serem isoladas, pois estão distantes do comportamento normal. O algoritmo calcula um score de anomalia baseado no comprimento médio do caminho necessário para isolar cada ponto.

## 🚀 Funcionalidades

- Carregamento automático de dados de planilhas Excel
- Pré-processamento e normalização de dados contábeis
- Codificação inteligente de variáveis categóricas
- Detecção automática de anomalias usando Isolation Forest
- Classificação de lançamentos como "Normal" ou "Anomalia"
- Exportação de resultados em formato Excel
- Relatório detalhado com todos os lançamentos analisados

## 📦 Estrutura do Projeto

```
.
├── accounting_anomaly_detector.py    # Script principal
├── requirements.txt                   # Dependências do projeto
├── entrada/                           # Pasta para arquivos de entrada
│   └── dados_contabilidade.xlsx      # Planilha com dados contábeis
├── saida/                            # Pasta para resultados
│   └── dados_contabilidade_com_anomalias.xlsx
├── .gitignore                        # Arquivos ignorados pelo Git
└── README.md                         # Documentação
```

## 🔧 Requisitos

- Python 3.8+
- pandas
- scikit-learn
- openpyxl

## 📥 Instalação

1. Clone este repositório:
```bash
git clone <url-do-repositorio>
cd Cap09
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 💻 Como Usar

1. Coloque sua planilha Excel na pasta `entrada/` com o nome `dados_contabilidade.xlsx`

2. A planilha deve conter uma aba chamada `Lancamentos` com as seguintes colunas:
   - `ID_Lancamento`: Identificador único do lançamento
   - `Data`: Data do lançamento contábil
   - `Categoria`: Categoria contábil (ex: Receita, Despesa)
   - `Valor`: Valor do lançamento
   - `Tipo`: Tipo de operação (ex: Débito, Crédito)

3. Execute o script:
```bash
python accounting_anomaly_detector.py
```

4. Os resultados serão salvos em `saida/dados_contabilidade_com_anomalias.xlsx`

## 📊 Interpretando os Resultados

O arquivo de saída conterá todas as colunas originais mais uma coluna adicional:

- **Anomalia**: Classificação do lançamento
  - `Normal`: Lançamento dentro do padrão esperado
  - `Anomalia`: Lançamento com características atípicas que requer revisão

### Recomendações

- Lançamentos marcados como "Anomalia" devem ser revisados por um auditor
- Nem toda anomalia é necessariamente um erro ou fraude
- O modelo usa 10% de contaminação (ajustável) como threshold

## ⚙️ Configurações

No arquivo `accounting_anomaly_detector.py`, você pode ajustar:

- **contamination**: Proporção esperada de anomalias (padrão: 0.1 = 10%)
- **random_state**: Semente para reprodutibilidade (padrão: 42)

```python
modelo = IsolationForest(contamination=0.1, random_state=42)
```

## 📈 Possíveis Melhorias Futuras

- Implementação de outros algoritmos (Local Outlier Factor, One-Class SVM)
- Dashboard interativo para visualização de anomalias
- Análise temporal de tendências
- Integração com sistemas ERP
- Exportação de relatórios em PDF
- API REST para integração com outros sistemas

## 📄 Licença

Este projeto está disponível para uso educacional e profissional.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

---

**Desenvolvido com foco em auditoria contábil e detecção inteligente de anomalias**
