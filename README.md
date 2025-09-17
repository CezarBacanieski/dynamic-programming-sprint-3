# Sistema de Controle de Consumo - DASA

## 👥 Integrantes do Grupo

- **Milton Cezar Bacanieski** - RM555206
- **Lorenzo Hayashi Mangini** - RM554901
- **Vitor Bebiano Mulford** - RM555026
- **Victorio Maia Bastelli** - RM554723

## 📋 Sobre o Projeto

Este projeto foi desenvolvido para resolver o desafio de **baixa visibilidade no apontamento de consumo nas unidades** da Dasa. O sistema implementa estruturas de dados clássicas para registrar, organizar e consultar o consumo diário de insumos (reagentes e descartáveis) nas unidades de diagnóstico.

## 🎯 Objetivo

Criar um sistema eficiente que permita:

- Registrar consumo diário de insumos em ordem cronológica
- Consultar histórico de consumos de forma rápida
- Buscar insumos específicos no registro
- Organizar dados por diferentes critérios (quantidade, validade)

## 🔧 Estruturas Implementadas

### 1. **Fila (Queue) - 30 pts**

- **Propósito**: Registra consumo diário em ordem cronológica (FIFO)
- **Uso**: Processa consumos na ordem em que foram registrados
- **Métodos**: `enqueue()`, `dequeue()`, `peek()`, `is_empty()`, `size()`

### 2. **Pilha (Stack) - 30 pts**

- **Propósito**: Consultas em ordem inversa - últimos consumos primeiro (LIFO)
- **Uso**: Visualiza rapidamente os consumos mais recentes
- **Métodos**: `push()`, `pop()`, `top()`, `is_empty()`, `size()`

### 3. **Estruturas de Busca - 20 pts**

#### Busca Sequencial

- **Complexidade**: O(n)
- **Uso**: Localiza insumos por nome (busca textual)
- **Vantagem**: Funciona em listas não ordenadas

#### Busca Binária

- **Complexidade**: O(log n)
- **Uso**: Localiza insumos por ID específico
- **Vantagem**: Muito mais rápida em listas grandes ordenadas

### 4. **Algoritmos de Ordenação - 30 pts**

#### Merge Sort

- **Complexidade**: O(n log n) - estável
- **Uso**: Ordena insumos por quantidade consumida
- **Vantagem**: Performance consistente, ideal para dados grandes

#### Quick Sort

- **Complexidade**: O(n log n) médio, O(n²) pior caso
- **Uso**: Ordena insumos por data de validade
- **Vantagem**: Geralmente mais rápido na prática, eficiente em memória

## 🚀 Como Executar

```bash
python main.py
```

## 📊 Funcionalidades do Sistema

1. **Geração de Dados Simulados**: Cria automaticamente dados de teste representando insumos reais
2. **Registro de Consumo**: Armazena consumos nas estruturas (fila, pilha, histórico)
3. **Processamento Cronológico**: Processa consumos usando fila (ordem de chegada)
4. **Consulta de Últimos Consumos**: Usa pilha para mostrar consumos mais recentes
5. **Busca de Insumos**: Implementa busca sequencial e binária
6. **Ordenação de Dados**: Organiza insumos por quantidade ou validade

## 🏗️ Estrutura do Código

```
├── main.py                 # Sistema completo
├── README.md              # Este arquivo
└── RELATORIO.md           # Relatório detalhado
```

### Classes Principais:

- `Insumo`: Representa um insumo com suas propriedades
- `FilaConsumo`: Implementa fila para registro cronológico
- `PilhaConsulta`: Implementa pilha para consultas inversas
- `SistemaConsumo`: Classe principal que integra todas as funcionalidades

## 💡 Exemplo de Saída

```
=== SISTEMA DE CONTROLE DE CONSUMO - DASA ===

1. REGISTRANDO CONSUMOS NO SISTEMA
✓ Consumo registrado: ID: 1 | Reagente Hemoglobina | Qtd: 45 ml | Validade: 2025-12-15 | R$ 89.50

=== PROCESSAMENTO CRONOLÓGICO (FILA) ===
Processando: ID: 1 | Reagente Hemoglobina | Qtd: 45 ml | Validade: 2025-12-15 | R$ 89.50

=== ÚLTIMOS 5 CONSUMOS (PILHA) ===
Último consumo 1: ID: 10 | Luvas Descartáveis | Qtd: 100 unid | Validade: 2026-03-20 | R$ 25.00
```

## 🎯 Contexto de Aplicação na DASA

Este sistema resolve diretamente os problemas identificados no desafio:

- **Registro Preciso**: Fila garante ordem cronológica dos consumos
- **Consulta Rápida**: Pilha permite acesso imediato aos últimos consumos
- **Localização Eficiente**: Buscas sequencial e binária para diferentes cenários
- **Organização Inteligente**: Ordenação por critérios relevantes (quantidade/validade)
- **Controle de Estoque**: Dados organizados facilitam previsão de reposição
- **Redução de Custos**: Melhor visibilidade evita desperdícios e faltas

## 📈 Benefícios Esperados

- ✅ **Precisão**: Registro exato do consumo diário
- ✅ **Agilidade**: Consultas rápidas e eficientes
- ✅ **Organização**: Dados estruturados e ordenados
- ✅ **Previsibilidade**: Melhor controle de estoque
- ✅ **Economia**: Redução de custos operacionais
