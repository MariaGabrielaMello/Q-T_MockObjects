"""
Exemplo de uso da classe NumberAscOrder para ordenar números da Mega Sena
"""

from src.custom_stack_class import CustomStack
from src.number_asc_order import NumberAscOrder


def exemplo_sorteio_mega_sena():
    """
    Simula um sorteio da Mega Sena e ordena os números sorteados
    """
    print("=" * 60)
    print("SIMULAÇÃO DE SORTEIO DA MEGA SENA")
    print("=" * 60)
    
    # Criar uma pilha para armazenar os números sorteados
    # Mega Sena sorteia 6 números
    pilha_numeros = CustomStack(6)
    
    # Números sorteados na ordem do sorteio (simulação)
    numeros_sorteados = [23, 5, 44, 12, 38, 50]
    
    print("\n📋 Números sorteados na ordem do sorteio:")
    for i, numero in enumerate(numeros_sorteados, 1):
        print(f"   {i}º número sorteado: {numero}")
        pilha_numeros.push(numero)
    
    print(f"\n📊 Situação da pilha:")
    print(f"   • Tamanho: {pilha_numeros.size()} números")
    print(f"   • Está vazia? {'Sim' if pilha_numeros.is_empty() else 'Não'}")
    print(f"   • Último número empilhado: {pilha_numeros.top()}")
    
    # Ordenar os números usando NumberAscOrder
    ordenador = NumberAscOrder()
    numeros_ordenados = ordenador.sort(pilha_numeros)
    
    print("\n🔢 Números ordenados em ordem crescente:")
    print(f"   {numeros_ordenados}")
    
    print(f"\n📊 Situação da pilha após ordenação:")
    print(f"   • Tamanho: {pilha_numeros.size()} números")
    print(f"   • Está vazia? {'Sim' if pilha_numeros.is_empty() else 'Não'}")
    
    print("\n" + "=" * 60)


def exemplo_pilha_vazia():
    """
    Demonstra o comportamento com uma pilha vazia
    """
    print("\n" + "=" * 60)
    print("EXEMPLO COM PILHA VAZIA")
    print("=" * 60)
    
    # Criar uma pilha vazia
    pilha_vazia = CustomStack(6)
    
    print(f"\n📊 Situação da pilha:")
    print(f"   • Tamanho: {pilha_vazia.size()} números")
    print(f"   • Está vazia? {'Sim' if pilha_vazia.is_empty() else 'Não'}")
    
    # Tentar ordenar pilha vazia
    ordenador = NumberAscOrder()
    numeros_ordenados = ordenador.sort(pilha_vazia)
    
    print("\n🔢 Resultado da ordenação:")
    print(f"   {numeros_ordenados}")
    print("   (Lista vazia retornada conforme esperado)")
    
    print("\n" + "=" * 60)


def exemplo_diversos_sorteios():
    """
    Demonstra múltiplos sorteios diferentes
    """
    print("\n" + "=" * 60)
    print("MÚLTIPLOS SORTEIOS DA MEGA SENA")
    print("=" * 60)
    
    sorteios = [
        [10, 23, 30, 41, 52, 59],
        [5, 15, 25, 35, 45, 55],
        [60, 50, 40, 30, 20, 10],
        [1, 2, 3, 4, 5, 6]
    ]
    
    ordenador = NumberAscOrder()
    
    for i, numeros in enumerate(sorteios, 1):
        print(f"\n🎲 Sorteio {i}:")
        print(f"   Ordem do sorteio: {numeros}")
        
        # Criar pilha e empilhar números
        pilha = CustomStack(6)
        for num in numeros:
            pilha.push(num)
        
        # Ordenar
        ordenados = ordenador.sort(pilha)
        print(f"   Ordem crescente:  {ordenados}")
    
    print("\n" + "=" * 60)


def exemplo_tratamento_erro():
    """
    Demonstra o tratamento de erro quando parâmetro inválido é passado
    """
    print("\n" + "=" * 60)
    print("EXEMPLO DE TRATAMENTO DE ERRO")
    print("=" * 60)
    
    ordenador = NumberAscOrder()
    
    # Tentar passar uma lista comum ao invés de CustomStack
    lista_comum = [1, 2, 3, 4, 5, 6]
    
    print(f"\n⚠️  Tentando passar uma lista comum: {lista_comum}")
    
    try:
        resultado = ordenador.sort(lista_comum)
        print(f"   Resultado: {resultado}")
    except ValueError as e:
        print(f"   ❌ Erro capturado: {e}")
        print("   ✅ Validação funcionou corretamente!")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    # Executar todos os exemplos
    exemplo_sorteio_mega_sena()
    exemplo_pilha_vazia()
    exemplo_diversos_sorteios()
    exemplo_tratamento_erro()
    
    print("\n✅ Todos os exemplos foram executados com sucesso!")
