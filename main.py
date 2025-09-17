from datetime import datetime, timedelta
import random
from typing import List, Optional, Tuple

class Insumo:
    def __init__(self, id: int, nome: str, quantidade: int, validade: str, unidade: str, preco: float):
        self.id = id
        self.nome = nome
        self.quantidade = quantidade
        self.validade = datetime.strptime(validade, "%Y-%m-%d")
        self.unidade = unidade
        self.preco = preco
        self.timestamp = datetime.now()
    
    def __str__(self):
        return f"ID: {self.id} | {self.nome} | Qtd: {self.quantidade} {self.unidade} | Validade: {self.validade.strftime('%Y-%m-%d')} | R$ {self.preco:.2f}"

class FilaConsumo:
    """Fila para registrar consumo diário em ordem cronológica (FIFO)"""
    
    def __init__(self):
        self.items = []
    
    def enqueue(self, insumo: Insumo):
        """Adiciona insumo ao final da fila"""
        self.items.append(insumo)
    
    def dequeue(self) -> Optional[Insumo]:
        """Remove e retorna o primeiro insumo da fila"""
        if self.is_empty():
            return None
        return self.items.pop(0)
    
    def is_empty(self) -> bool:
        return len(self.items) == 0
    
    def size(self) -> int:
        return len(self.items)
    
    def peek(self) -> Optional[Insumo]:
        """Visualiza o primeiro item sem removê-lo"""
        if self.is_empty():
            return None
        return self.items[0]

class PilhaConsulta:
    """Pilha para consultas em ordem inversa (LIFO) - últimos consumos primeiro"""
    
    def __init__(self):
        self.items = []
    
    def push(self, insumo: Insumo):
        """Adiciona insumo ao topo da pilha"""
        self.items.append(insumo)
    
    def pop(self) -> Optional[Insumo]:
        """Remove e retorna o item do topo da pilha"""
        if self.is_empty():
            return None
        return self.items.pop()
    
    def is_empty(self) -> bool:
        return len(self.items) == 0
    
    def size(self) -> int:
        return len(self.items)
    
    def top(self) -> Optional[Insumo]:
        """Visualiza o item do topo sem removê-lo"""
        if self.is_empty():
            return None
        return self.items[-1]

class SistemaConsumo:
    """Sistema principal para controle de consumo de insumos"""
    
    def __init__(self):
        self.fila_consumo = FilaConsumo()
        self.pilha_consulta = PilhaConsulta()
        self.historico = []  # Para buscas e ordenação
    
    def registrar_consumo(self, insumo: Insumo):
        """Registra consumo de insumo nas estruturas"""
        self.fila_consumo.enqueue(insumo)
        self.pilha_consulta.push(insumo)
        self.historico.append(insumo)
        print(f"✓ Consumo registrado: {insumo}")
    
    def processar_consumo_cronologico(self):
        """Processa consumos em ordem cronológica (FIFO)"""
        print("\n=== PROCESSAMENTO CRONOLÓGICO (FILA) ===")
        count = 0
        while not self.fila_consumo.is_empty() and count < 5:
            insumo = self.fila_consumo.dequeue()
            print(f"Processando: {insumo}")
            count += 1
    
    def consultar_ultimos_consumos(self, quantidade: int = 5):
        """Consulta últimos consumos usando pilha (LIFO)"""
        print(f"\n=== ÚLTIMOS {quantidade} CONSUMOS (PILHA) ===")
        temp_items = []
        count = 0
        
        while not self.pilha_consulta.is_empty() and count < quantidade:
            insumo = self.pilha_consulta.pop()
            print(f"Último consumo {count + 1}: {insumo}")
            temp_items.append(insumo)
            count += 1
        
        # Restaura os items na pilha
        for item in reversed(temp_items):
            self.pilha_consulta.push(item)
    
    def busca_sequencial(self, nome_insumo: str) -> List[Insumo]:
        """Busca sequencial por nome do insumo"""
        resultados = []
        for insumo in self.historico:
            if nome_insumo.lower() in insumo.nome.lower():
                resultados.append(insumo)
        return resultados
    
    def busca_binaria(self, target_id: int) -> Optional[Insumo]:
        """Busca binária por ID (requer lista ordenada por ID)"""
        # Ordena por ID para busca binária
        historico_ordenado = sorted(self.historico, key=lambda x: x.id)
        
        left, right = 0, len(historico_ordenado) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if historico_ordenado[mid].id == target_id:
                return historico_ordenado[mid]
            elif historico_ordenado[mid].id < target_id:
                left = mid + 1
            else:
                right = mid - 1
        
        return None
    
    def merge_sort(self, arr: List[Insumo], criterio: str = 'quantidade') -> List[Insumo]:
        """Merge Sort para ordenação por quantidade ou validade"""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = self.merge_sort(arr[:mid], criterio)
        right = self.merge_sort(arr[mid:], criterio)
        
        return self._merge(left, right, criterio)
    
    def _merge(self, left: List[Insumo], right: List[Insumo], criterio: str) -> List[Insumo]:
        """Função auxiliar para merge sort"""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            if criterio == 'quantidade':
                if left[i].quantidade <= right[j].quantidade:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
            elif criterio == 'validade':
                if left[i].validade <= right[j].validade:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    def quick_sort(self, arr: List[Insumo], criterio: str = 'quantidade') -> List[Insumo]:
        """Quick Sort para ordenação"""
        if len(arr) <= 1:
            return arr
        
        pivot = arr[len(arr) // 2]
        left = []
        middle = []
        right = []
        
        for insumo in arr:
            if criterio == 'quantidade':
                if insumo.quantidade < pivot.quantidade:
                    left.append(insumo)
                elif insumo.quantidade == pivot.quantidade:
                    middle.append(insumo)
                else:
                    right.append(insumo)
            elif criterio == 'validade':
                if insumo.validade < pivot.validade:
                    left.append(insumo)
                elif insumo.validade == pivot.validade:
                    middle.append(insumo)
                else:
                    right.append(insumo)
        
        return (self.quick_sort(left, criterio) + 
                middle + 
                self.quick_sort(right, criterio))

def gerar_dados_simulados() -> List[Insumo]:
    """Gera dados simulados de insumos"""
    nomes_insumos = [
        "Reagente Hemoglobina", "Seringa 10ml", "Tubo Coleta Sangue",
        "Álcool 70%", "Luvas Descartáveis", "Reagente Glicose",
        "Papel Filtro", "Agulha 25G", "Reagente Ureia",
        "Algodão Hidrófilo", "Lanceta Descartável", "Reagente Creatinina"
    ]
    
    unidades = ["ml", "unid", "g", "litro", "caixa"]
    insumos = []
    
    for i in range(20):
        nome = random.choice(nomes_insumos)
        quantidade = random.randint(1, 100)
        # Gera datas de validade entre hoje e 2 anos no futuro
        dias_futuro = random.randint(30, 730)
        validade = (datetime.now() + timedelta(days=dias_futuro)).strftime("%Y-%m-%d")
        unidade = random.choice(unidades)
        preco = round(random.uniform(5.0, 200.0), 2)
        
        insumo = Insumo(i+1, nome, quantidade, validade, unidade, preco)
        insumos.append(insumo)
    
    return insumos

def main():
    print("=== SISTEMA DE CONTROLE DE CONSUMO - DASA ===\n")
    
    # Inicializa sistema
    sistema = SistemaConsumo()
    
    # Gera dados simulados
    insumos_simulados = gerar_dados_simulados()
    
    # Registra consumos no sistema
    print("1. REGISTRANDO CONSUMOS NO SISTEMA")
    print("-" * 50)
    for insumo in insumos_simulados[:10]:  # Registra 10 consumos
        sistema.registrar_consumo(insumo)
    
    # Demonstra uso da FILA (ordem cronológica)
    sistema.processar_consumo_cronologico()
    
    # Demonstra uso da PILHA (últimos consumos)
    sistema.consultar_ultimos_consumos()
    
    # Demonstra BUSCA SEQUENCIAL
    print("\n2. BUSCA SEQUENCIAL")
    print("-" * 30)
    resultados = sistema.busca_sequencial("Reagente")
    print(f"Encontrados {len(resultados)} insumos com 'Reagente':")
    for r in resultados[:3]:  # Mostra apenas os 3 primeiros
        print(f"  • {r}")
    
    # Demonstra BUSCA BINÁRIA
    print("\n3. BUSCA BINÁRIA")
    print("-" * 20)
    insumo_encontrado = sistema.busca_binaria(5)
    if insumo_encontrado:
        print(f"Insumo ID 5 encontrado: {insumo_encontrado}")
    else:
        print("Insumo ID 5 não encontrado")
    
    # Demonstra MERGE SORT
    print("\n4. ORDENAÇÃO - MERGE SORT (por quantidade)")
    print("-" * 45)
    historico_merge = sistema.merge_sort(sistema.historico.copy(), 'quantidade')
    print("Primeiros 5 insumos ordenados por quantidade:")
    for insumo in historico_merge[:5]:
        print(f"  • {insumo}")
    
    # Demonstra QUICK SORT
    print("\n5. ORDENAÇÃO - QUICK SORT (por validade)")
    print("-" * 42)
    historico_quick = sistema.quick_sort(sistema.historico.copy(), 'validade')
    print("Primeiros 5 insumos ordenados por validade:")
    for insumo in historico_quick[:5]:
        print(f"  • {insumo}")
    
    print(f"\n=== RELATÓRIO FINAL ===")
    print(f"Total de consumos registrados: {len(sistema.historico)}")
    print(f"Itens restantes na fila: {sistema.fila_consumo.size()}")
    print(f"Itens na pilha: {sistema.pilha_consulta.size()}")

if __name__ == "__main__":
    main()