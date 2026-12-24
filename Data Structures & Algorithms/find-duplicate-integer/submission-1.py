class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[fast] #or just do fast = fast[nums[fast]]
            fast = nums[fast]
            if slow == fast:
                break #hold the slow pointer there
            
        slow2 = 0 
        while slow2 != slow:
            slow2 = nums[slow2]
            slow = nums[slow]
        return slow2 #slow and slow2 store indecies


        
