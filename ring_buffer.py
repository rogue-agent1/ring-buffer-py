#!/usr/bin/env python3
"""Fixed-size ring buffer."""
class RingBuffer:
    def __init__(self,capacity):self.cap=capacity;self.buf=[None]*capacity;self.head=0;self.size=0
    def push(self,item):
        self.buf[(self.head+self.size)%self.cap]=item
        if self.size==self.cap:self.head=(self.head+1)%self.cap
        else:self.size+=1
    def to_list(self):return[self.buf[(self.head+i)%self.cap] for i in range(self.size)]
