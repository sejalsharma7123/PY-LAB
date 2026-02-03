'''Given an array arr, rotate the array by one position in clockwise direction.'''

class Solution:
    def rotate(self, arr):
        arr.insert(0, arr.pop())