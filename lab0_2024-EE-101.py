# -*- coding: utf-8 -*-
"""
Created on Wed Sep 17 04:34:37 2025

@author: Nimra
"""
#%%
def foo(string):
    if string[::1]==string[::-1]:
        print(f"{string} is a palindrome")
    else:
        print(f"{string} is not a palindrome")
foo("maam")
#%% (#using stack)
def foo(string):
    stack=[]
    for i in string:
        stack.append(i)
    new_string=""
    while len(stack)!=0:
        new_string+=stack.pop()
    if new_string==string:
        print(f"{string} is a palindrome")
    else:
        print(f"{string} is not a palindrome")
string=input("Enter string:")
foo(string)
#%%
class Stack:
    def __init__(self):
        self.stack=[]
    def push_item(self,item1):
        self.stack.append(item1)
        print("After pushing,the stack is",self.stack)
    def peek(self):
        if self.is_empty():
            return None
        else:
            print("After peeking element",self.stack[-1])
    def pop_item(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            print("The popped item is",self.stack.pop())
        
    def is_empty(self):
        return len(self.stack)==0
stack=Stack()
stack.push_item(1)
stack.push_item(2)
stack.peek()
stack.pop_item()
stack.is_empty()
#%%
def foo():
    stack=[]
    #Making Stack
    for i in range(1,6):
        number=int(input("Enter a number:"))
        stack.append(number)
    print("Stack:",stack)
    #peek element
    print("The peeked number is",stack[-1])
    #Pop element
    Number=stack.pop()
    print("The popped number is",Number)
    
    is_empty=True
    if len(stack)!=0:
        is_empty=False
        print(is_empty)
    else:
        print(is_empty)
foo()
#%%
class Stack:
    def __init__(self):
        self.stack=[]
    def push(self):
        for i in range(1,6):
            push_item=int(input("Enter a number:"))
            self.stack.append(push_item)
        print("Stack:",self.stack)
    def peek(self):
        if len(self.stack)!=0:
            print("The peeked element is ",self.stack[-1])
    def pop(self):
        if len(self.stack)!=0:
           print("The popped element is ",self.stack.pop())
    def is_empty(self):
        is_empty=False
        if len(self.stack)==0:
            is_empty=True
            print(is_empty)
        else:
            print(is_empty)
        
stack=Stack()
stack.push()
stack.peek()
stack.pop()
stack.is_empty()