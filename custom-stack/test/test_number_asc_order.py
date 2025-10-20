import pytest
from unittest.mock import MagicMock
from src.number_asc_order import NumberAscOrder
from src.custom_stack_class import CustomStack, StackEmptyException


class TestNumberAscOrder:
    
    def test_sort_with_6_random_numbers(self, mocker):
        """
        Testa ordenação de uma pilha com 6 números da Mega Sena sorteados aleatoriamente.
        Cenário: pilha de 6 posições contendo os 6 números sorteados
        """
        # Arrange - números sorteados da Mega Sena (exemplo: 45, 12, 33, 08, 51, 27)
        sorted_numbers = [8, 12, 27, 33, 45, 51]
        unsorted_numbers = [45, 12, 33, 8, 51, 27]  # Ordem do sorteio
        
        # Mock da CustomStack
        mock_stack = mocker.Mock(spec=CustomStack)
        
        # Configura o comportamento do mock
        # is_empty() retorna False enquanto houver números, depois True
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, True]
        
        # pop() retorna os números na ordem que foram empilhados (LIFO)
        # Como a pilha é LIFO, vamos simular que os números saem na ordem inversa
        mock_stack.pop.side_effect = unsorted_numbers
        
        # Act
        sorter = NumberAscOrder()
        result = sorter.sort(mock_stack)
        
        # Assert
        assert result == sorted_numbers
        assert len(result) == 6
        assert mock_stack.pop.call_count == 6
        assert mock_stack.is_empty.call_count == 7  # 6 False + 1 True
    
    
    def test_sort_with_empty_stack(self, mocker):
        """
        Testa ordenação de uma pilha vazia.
        Cenário: pilha de 6 posições, mas vazia (sem números sorteados)
        """
        # Arrange
        mock_stack = mocker.Mock(spec=CustomStack)
        
        # Configura o comportamento do mock para pilha vazia
        mock_stack.is_empty.return_value = True
        
        # Act
        sorter = NumberAscOrder()
        result = sorter.sort(mock_stack)
        
        # Assert
        assert result == []
        assert len(result) == 0
        assert mock_stack.pop.call_count == 0  # pop não deve ser chamado
        assert mock_stack.is_empty.call_count == 1
    
    
    def test_sort_with_invalid_parameter(self):
        """
        Testa o comportamento quando o parâmetro não é uma CustomStack.
        """
        # Arrange
        sorter = NumberAscOrder()
        invalid_param = [1, 2, 3]  # Uma lista comum, não uma CustomStack
        
        # Act & Assert
        with pytest.raises(ValueError, match="O parâmetro deve ser uma instância de CustomStack"):
            sorter.sort(invalid_param)
    
    
    def test_sort_with_stack_raising_exception(self, mocker):
        """
        Testa o comportamento quando a pilha lança StackEmptyException durante pop.
        """
        # Arrange
        mock_stack = mocker.Mock(spec=CustomStack)
        
        # Simula que is_empty retorna False mas pop lança exceção
        mock_stack.is_empty.side_effect = [False, True]
        mock_stack.pop.side_effect = StackEmptyException()
        
        # Act
        sorter = NumberAscOrder()
        result = sorter.sort(mock_stack)
        
        # Assert
        assert result == []  # Deve retornar lista vazia
        assert mock_stack.pop.call_count == 1
    
    
    def test_sort_preserves_ascending_order(self, mocker):
        """
        Testa que números já ordenados continuam ordenados.
        """
        # Arrange
        numbers = [5, 10, 15, 20, 25, 30]
        
        mock_stack = mocker.Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, True]
        mock_stack.pop.side_effect = numbers
        
        # Act
        sorter = NumberAscOrder()
        result = sorter.sort(mock_stack)
        
        # Assert
        assert result == numbers
        assert result == sorted(result)  # Verifica que está ordenado
    
    
    def test_sort_with_duplicate_numbers(self, mocker):
        """
        Testa ordenação com números duplicados (caso edge, embora improvável na Mega Sena).
        """
        # Arrange
        numbers = [10, 5, 10, 20, 5, 15]
        expected = [5, 5, 10, 10, 15, 20]
        
        mock_stack = mocker.Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, True]
        mock_stack.pop.side_effect = numbers
        
        # Act
        sorter = NumberAscOrder()
        result = sorter.sort(mock_stack)
        
        # Assert
        assert result == expected
    
    
    def test_sort_integration_with_real_stack(self):
        """
        Teste de integração usando uma CustomStack real (não mock).
        Simula um sorteio real da Mega Sena.
        """
        # Arrange - Cria uma pilha real com 6 posições
        real_stack = CustomStack(6)
        
        # Números sorteados da Mega Sena em ordem de sorteio
        lottery_numbers = [23, 5, 44, 12, 38, 50]
        expected_sorted = [5, 12, 23, 38, 44, 50]
        
        # Empilha os números na ordem do sorteio
        for num in lottery_numbers:
            real_stack.push(num)
        
        # Act
        sorter = NumberAscOrder()
        result = sorter.sort(real_stack)
        
        # Assert
        assert result == expected_sorted
        assert len(result) == 6
        assert real_stack.is_empty() == True  # A pilha deve estar vazia após sort
    
    
    def test_sort_integration_with_real_empty_stack(self):
        """
        Teste de integração com uma CustomStack real vazia.
        """
        # Arrange
        real_stack = CustomStack(6)
        
        # Act
        sorter = NumberAscOrder()
        result = sorter.sort(real_stack)
        
        # Assert
        assert result == []
        assert real_stack.is_empty() == True
