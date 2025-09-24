# Palindrome.py
# 9/9/2024

from Stack import Stack
from Queue import Queue
import string

def palindrome(phrase):

    """Pre: phrase is a string.
       Post:  Returns 1 if palindrome and -1 otherwise."""

    forward = Queue()
    backwards = Stack()
    (forward, backwards) = extractLetters(phrase, forward, backwards)
    return sameSequence(forward, backwards)

    def extractLetters(phrase, q, s):

        """Pre: phrase is a string.
           Post: lowercase alphabet characters are pushed on stack
           and enqueued to queue."""
        
        for ch in phrase:
            if ch.isalpha():
                ch = ch.lower()
                q.enqueue(ch)
                s.push(ch)
        return (q, s)        

    def sameSequence(q, s):

        """Pre: q and s are non-empty queues and stacks.
           Post: returns True if same sequence is returned from q and s."""

        while q.size() > 0:
            ch1 = q.dequeue()
            ch2 = s.pop()
            if ch1 != ch2:
                return False
            return True
    
