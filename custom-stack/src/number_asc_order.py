from src.custom_stack_class import CustomStack, StackEmptyException


class NumberAscOrder:
    
    def sort(self, stack):
        """
        Ordena os números de uma CustomStack em ordem ascendente.
        
        Args:
            stack: Uma instância de CustomStack contendo números
            
        Returns:
            list: Uma lista ordenada com os números da pilha
            
        Raises:
            ValueError: Se o parâmetro não for uma instância de CustomStack
        """
        if not isinstance(stack, CustomStack):
            raise ValueError("O parâmetro deve ser uma instância de CustomStack")
        
        numbers = []
        
        # Desempilha todos os números da pilha
        while not stack.is_empty():
            try:
                numbers.append(stack.pop())
            except StackEmptyException:
                break
        
        # Ordena a lista em ordem ascendente
        numbers.sort()
        
        return numbers
