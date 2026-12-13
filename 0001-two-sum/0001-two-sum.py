from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # ข้อ 1: ต้องย่อหน้า (Indent) ข้างใน 4 spaces
        # ข้อ 2: ต้องวนลูปตาม index ด้วย range(len(nums)) ไม่ใช่ list[int]
        for i in range(len(nums)):
            x = target - nums[i]  # ข้อ 3: ต้องใช้ nums[i] ไม่ใช่ i อย่างเดียว
            
            # ข้อ 4: ต้องหา x ใน nums และต้องไม่ใช่ตัวเดิม (ตรวจ index ไม่ซ้ำ)
            # ใช้ .index() จะได้ index ของตัวที่เหลือ
            if x in nums:
                j = nums.index(x)
                if i != j:  # ป้องกันการใช้ตัวเดิม (เช่น target=6, nums=[3,3] ต้องได้ [0,1])
                    return [i, j]
        return []  # ถ้าไม่มีให้คืนค่านี้