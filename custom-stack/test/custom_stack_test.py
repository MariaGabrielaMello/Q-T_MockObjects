import pytest
from src.custom_stack_class import *


def test_push_one_elementinstack():
    """Test pushing one element into the stack"""
    element_value = 5.0
    value = 0.0

    cut = CustomStack(5)
    cut.push(element_value)
    assert cut.is_empty() == False
    assert element_value == cut.top()
    assert 1 == cut.size()


def test_stack_is_empty_initially():
    """Test that a new stack is empty"""
    cut = CustomStack(5)
    assert cut.is_empty() == True
    assert cut.size() == 0


def test_push_multiple_elements():
    """Test pushing multiple elements into the stack"""
    cut = CustomStack(5)
    cut.push(1)
    cut.push(2)
    cut.push(3)
    
    assert cut.size() == 3
    assert cut.top() == 3
    assert cut.is_empty() == False


def test_push_raises_exception_when_full():
    """Test that pushing to a full stack raises StackFullException"""
    cut = CustomStack(3)
    cut.push(1)
    cut.push(2)
    cut.push(3)
    
    # Stack is now full (3 elements, limit is 3)
    with pytest.raises(StackFullException):
        cut.push(4)


def test_pop_returns_last_element():
    """Test that pop returns and removes the last element"""
    cut = CustomStack(5)
    cut.push(10)
    cut.push(20)
    cut.push(30)
    
    popped = cut.pop()
    assert popped == 30
    assert cut.size() == 2
    assert cut.top() == 20


def test_pop_raises_exception_when_empty():
    """Test that popping from an empty stack raises StackEmptyException"""
    cut = CustomStack(5)
    
    with pytest.raises(StackEmptyException):
        cut.pop()


def test_pop_until_empty():
    """Test popping all elements until stack is empty"""
    cut = CustomStack(3)
    cut.push(1)
    cut.push(2)
    
    assert cut.pop() == 2
    assert cut.pop() == 1
    assert cut.is_empty() == True


def test_top_raises_exception_when_empty():
    """Test that calling top on an empty stack raises StackEmptyException"""
    cut = CustomStack(5)
    
    with pytest.raises(StackEmptyException):
        cut.top()


def test_top_does_not_remove_element():
    """Test that top returns the last element without removing it"""
    cut = CustomStack(5)
    cut.push(100)
    cut.push(200)
    
    top_element = cut.top()
    assert top_element == 200
    assert cut.size() == 2  # Size should remain the same


def test_push_pop_sequence():
    """Test a sequence of push and pop operations"""
    cut = CustomStack(5)
    
    cut.push(1)
    cut.push(2)
    assert cut.pop() == 2
    cut.push(3)
    cut.push(4)
    assert cut.pop() == 4
    assert cut.pop() == 3
    assert cut.top() == 1
    assert cut.size() == 1