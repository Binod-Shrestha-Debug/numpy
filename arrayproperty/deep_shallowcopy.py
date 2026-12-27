import numpy as np
"""
1. Shallow Copy
Definition: Shallow copy means creating a new copy of an object, but the objects inside it are still shared with the original object.

In simple words: You create a new bag, but the things inside the bag are shared with the original bag.

Real-life example: Imagine you and your friend have separate school bags, but both of you use the same books. If your friend changes something in a shared book, you will also see that change.
2. Deep Copy
Definition: Deep copy means creating a completely independent copy of an object, including all the objects inside it.

In simple words: You create a new bag with completely separate copies of everything inside it.

Real-life example: Imagine you and your friend have separate school bags, and both of you have your own books. If your friend writes something in their book, your book will remain unchanged.
3. Main Difference
Shallow Copy	Deep Copy
Creates a new outer object.	Creates a completely independent copy.
Inner objects are shared.	Inner objects are also copied.
Changes to shared inner objects can affect the original.	Changes do not affect the original.
Easy way to remember:
- Shallow Copy: Separate outside, shared inside.
- Deep Copy: Separate outside, separate inside.
"""