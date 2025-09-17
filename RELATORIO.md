# RELATÓRIO TÉCNICO - Sistema de Controle de Consumo DASA

## Análise das Estruturas de Dados Implementadas

### 1. FILA (Queue) - Registro Cronológico

**Implementação**: Utilizamos uma lista Python com operações FIFO (First In, First Out).

**Contexto no Problema**: A fila é fundamental para manter a ordem cronológica dos consumos, permitindo que o sistema processe os registros na sequência temporal correta. Isso é crucial para:

- Rastreabilidade de consumos por período
- Processamento sequencial para relatórios
- Auditoria temporal dos registros

**Complexidade**:

- Inserção (enqueue): O(1)
- Remoção (dequeue): O(n) devido ao deslocamento de elementos

**Vantagem**: Mantém a ordem natural de ocorrência dos eventos.

### 2. PILHA (Stack) - Consultas Inversas

**Implementação**: Lista Python com operações LIFO (Last In, First Out).

**Contexto no Problema**: A pilha permite acesso rápido aos consumos mais recentes, essencial para:

- Consultas de emergência sobre últimos consumos
- Análise de tendências recentes
- Verificação rápida de atividades mais recentes

**Complexidade**:

- Inserção (push): O(1)
- Remoção (pop): O(1)

**Vantagem**: Acesso imediato aos dados mais relevantes (recentes).

### 3. BUSCA SEQUENCIAL

**Implementação**: Percorre linearmente a lista comparando cada elemento.

**Contexto no Problema**: Ideal para buscas por nome de insumo, pois permite:

- Busca por substring (ex: todos reagentes)
- Funciona sem necessidade de ordenação prévia
- Útil para buscas textuais flexíveis

**Complexidade**: O(n)

**Uso Prático**: Localizar todos os consumos de um tipo específico de insumo.

### 4. BUSCA BINÁRIA

**Implementação**: Divide repetitivamente o espaço de busca pela metade.

**Contexto no Problema**: Eficiente para busca por ID específico quando:

- Há necessidade de localizar registros únicos rapidamente
- O volume de dados é grande
- Precisão e velocidade são prioritárias

**Complexidade**: O(log n)

**Pré-requisito**: Lista ordenada por ID.

### 5. MERGE SORT

**Implementação**: Algoritmo de divisão e conquista que divide a lista recursivamente.

**Contexto no Problema**: Escolhido para ordenar por quantidade consumida devido a:

- Performance consistente O(n log n) em todos os casos
- Estabilidade (mantém ordem relativa de elementos iguais)
- Eficiência para grandes volumes de dados

**Aplicação**: Organizar insumos do menor para maior consumo, facilitando identificação de itens com baixo/alto uso.

### 6. QUICK SORT

**Implementação**: Seleciona um pivô e particiona a lista em elementos menores e maiores.

**Contexto no Problema**: Utilizado para ordenar por validade porque:

- Geralmente mais rápido na prática
- Eficiente em memória (in-place)
- Adequado para identificar produtos próximos ao vencimento

**Complexidade**: O(n log n) médio, O(n²) pior caso.

## Justificativa das Escolhas Técnicas

### Por que Fila para Registro?

O consumo de insumos é um processo temporal onde a ordem importa. A fila garante que:

- Primeiro consumo registrado é o primeiro processado
- Relatórios mantêm sequência cronológica
- Auditoria temporal é preservada

### Por que Pilha para Consultas?

Em cenários de diagnóstico, frequentemente precisamos saber "o que aconteceu por último":

- Último reagente usado em um equipamento
- Consumo mais recente de um insumo crítico
- Verificação rápida de atividades recentes

### Escolha dos Algoritmos de Ordenação

**Merge Sort para Quantidade**:

- Dados de quantidade podem ter muitos valores iguais
- Estabilidade preserva ordem de registro original
- Performance consistente independente da distribuição

**Quick Sort para Validade**:

- Datas tendem a ser mais distribuídas
- Performance superior na prática
- Identificação rápida de produtos vencendo

## Impacto na Solução do Problema Original

### Antes da Solução:

- Registros manuais esporádicos no SAP
- Baixa visibilidade do consumo real
- Dificuldade em previsão de reposição
- Possível desperdício ou falta de materiais

### Após Implementação:

- **Registro Automático**: Fila garante captura de todos os consumos
- **Consulta Imediata**: Pilha permite verificação instantânea de últimos consumos
- **Localização Eficiente**: Buscas rápidas por insumo específico
- **Análise Organizada**: Ordenação facilita identificação de padrões
- **Previsibilidade**: Dados estruturados melhoram planejamento

## Métricas de Performance Estimadas

Para uma unidade com 1000 registros diários:

| Operação                      | Sem Sistema    | Com Sistema  |
| ----------------------------- | -------------- | ------------ |
| Localizar consumo específico  | 15-30 min      | < 1 segundo  |
| Gerar relatório cronológico   | 1-2 horas      | < 5 segundos |
| Consultar últimos 10 consumos | 5-10 min       | Instantâneo  |
| Ordenar por criticidade       | Manual (horas) | < 3 segundos |

## Conclusão

A implementação das estruturas de dados clássicas fornece uma base sólida para resolver o problema de visibilidade no consumo de insumos. Cada estrutura atende a uma necessidade específica do contexto hospitalar, proporcionando:

- **Eficiência Operacional**: Redução drástica no tempo de consultas
- **Precisão de Dados**: Registro automático elimina falhas humanas
- **Capacidade Analítica**: Ordenação e busca facilitam tomada de decisões
- **Escalabilidade**: Algoritmos eficientes suportam crescimento do volume de dados

O sistema transforma um processo manual e propenso a erros em uma solução automatizada, precisa e eficiente, alinhada com os objetivos de modernização e otimização da Dasa.
